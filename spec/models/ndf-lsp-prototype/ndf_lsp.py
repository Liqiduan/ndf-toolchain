"""
NDF Language Server prototype — based on pygls + docutils.

Provides:
- textDocument/definition: :ndf-ref:`ID` -> .. _ID: jump
- textDocument/references: .. _ID: -> all :ndf-ref:`ID` locations
- textDocument/completion: :ndf-ref: -> ID list

Usage:
    python ndf_lsp.py [--spec-root PATH]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Optional

from lsprotocol import types as lsp
from pygls.lsp.server import LanguageServer

TARGET_RE = re.compile(r"^\.\.\s+_([A-Z0-9_-]+):", re.MULTILINE)
NDF_REF_RE = re.compile(r":ndf-ref:`(?:[^<`]*<)?([A-Z0-9_-]+)`", re.MULTILINE)
META_EDGE_RE = re.compile(
    r"^\s+:(refines|depends-on|conflicts-with|verifies|derived-from|couples-with|blocks|affects):\s+(.+)",
    re.MULTILINE,
)


class SpecIndex:
    def __init__(self, spec_root: Path):
        self.spec_root = spec_root.resolve()
        self.definitions: dict[str, list[tuple[str, int]]] = {}
        self.references: dict[str, list[tuple[str, int]]] = {}
        self.all_ids: list[str] = []
        self.rebuild()

    def _find_rst_files(self) -> list[Path]:
        return sorted(p for p in self.spec_root.rglob("*.rst") if p.is_file())

    def _line_of_offset(self, text: str, offset: int) -> int:
        return text[:offset].count("\n") + 1

    def rebuild(self):
        self.definitions.clear()
        self.references.clear()
        self.all_ids.clear()

        for f in self._find_rst_files():
            text = f.read_text(encoding="utf-8")
            uri = f.as_uri()

            for m in TARGET_RE.finditer(text):
                tag_id = m.group(1)
                line = self._line_of_offset(text, m.start())
                self.definitions.setdefault(tag_id, []).append((uri, line))
                if tag_id not in self.all_ids:
                    self.all_ids.append(tag_id)

            for m in NDF_REF_RE.finditer(text):
                tag_id = m.group(1)
                line = self._line_of_offset(text, m.start())
                self.references.setdefault(tag_id, []).append((uri, line))

            for m in META_EDGE_RE.finditer(text):
                ids_str = m.group(2).strip()
                for tag_id in re.split(r"[,\s]+", ids_str):
                    if tag_id and re.match(r"[A-Z0-9_-]+", tag_id):
                        line = self._line_of_offset(text, m.start())
                        self.references.setdefault(tag_id, []).append((uri, line))

        self.all_ids.sort()

    def find_definition(self, uri: str, line: int, char: int) -> Optional[str]:
        for tag_id, locs in self.definitions.items():
            for loc_uri, loc_line in locs:
                if loc_uri == uri and loc_line == line:
                    return tag_id
        line_text = self._get_line(uri, line)
        if line_text:
            for m in NDF_REF_RE.finditer(line_text):
                if m.start() <= char <= m.end():
                    return m.group(1)
        return None

    def _get_line(self, uri: str, line: int) -> Optional[str]:
        try:
            path = Path(uri.replace("file:///", "").replace("file://", ""))
            if not path.exists():
                for f in self._find_rst_files():
                    if f.as_uri() == uri:
                        path = f
                        break
            text = path.read_text(encoding="utf-8")
            lines = text.split("\n")
            if 0 < line <= len(lines):
                return lines[line - 1]
        except Exception:
            pass
        return None


server = LanguageServer("ndf-lsp", "v0.1")
spec_index: Optional[SpecIndex] = None


@server.feature(lsp.TEXT_DOCUMENT_DID_OPEN)
def did_open(params: lsp.DidOpenTextDocumentParams):
    pass


@server.feature(lsp.TEXT_DOCUMENT_DID_SAVE)
def did_save(params: lsp.DidSaveTextDocumentParams):
    if spec_index:
        spec_index.rebuild()


@server.feature(lsp.TEXT_DOCUMENT_DEFINITION)
def definition(params: lsp.TextDocumentPositionParams) -> list[lsp.Location]:
    if not spec_index:
        return []

    uri = params.text_document.uri
    line = params.position.line + 1
    char = params.position.character

    tag_id = spec_index.find_definition(uri, line, char)
    if not tag_id or tag_id not in spec_index.definitions:
        return []

    return [
        lsp.Location(
            uri=def_uri,
            range=lsp.Range(
                start=lsp.Position(line=def_line - 1, character=0),
                end=lsp.Position(line=def_line, character=0),
            ),
        )
        for def_uri, def_line in spec_index.definitions[tag_id]
    ]


@server.feature(lsp.TEXT_DOCUMENT_REFERENCES)
def references(params: lsp.ReferenceParams) -> list[lsp.Location]:
    if not spec_index:
        return []

    uri = params.text_document.uri
    line = params.position.line + 1
    char = params.position.character

    tag_id = spec_index.find_definition(uri, line, char)
    if not tag_id or tag_id not in spec_index.references:
        return []

    return [
        lsp.Location(
            uri=ref_uri,
            range=lsp.Range(
                start=lsp.Position(line=ref_line - 1, character=0),
                end=lsp.Position(line=ref_line, character=0),
            ),
        )
        for ref_uri, ref_line in spec_index.references[tag_id]
    ]


NDF_DIRECTIVES = [
    ("ndf-meta", "NDF clause metadata (kind, level, layer, status, since)"),
    ("ndf-option", "NDF design option (default, explore, unit)"),
    ("rationale", "NDF non-normative rationale block"),
]

NDF_ROLES = [
    ("ndf-ref", "NDF cross-reference to clause ID"),
    ("tbd", "NDF tracked hole marker"),
    ("dse", "NDF design-space exploration marker"),
]

NDF_META_FIELDS = [
    "kind", "level", "layer", "status", "since",
    "refines", "depends-on", "conflicts-with", "verifies",
    "derived-from", "couples-with", "blocks", "affects",
    "origin", "origin-status", "model", "date",
]

NDF_OPTION_FIELDS = [
    "default", "explore", "unit", "couples-with",
]


@server.feature(
    lsp.TEXT_DOCUMENT_COMPLETION,
    lsp.CompletionOptions(trigger_characters=[".", ":", "`"]),
)
def completion(params: lsp.CompletionParams) -> lsp.CompletionList:
    if not spec_index:
        return lsp.CompletionList(is_incomplete=False, items=[])

    uri = params.text_document.uri
    line = params.position.line + 1
    char = params.position.character

    line_text = spec_index._get_line(uri, line)
    if not line_text:
        return lsp.CompletionList(is_incomplete=False, items=[])

    prefix_before = line_text[:char]
    items = []

    # :ndf-ref:`ID` — ID completion
    if ":ndf-ref:`" in prefix_before:
        partial = ""
        match = re.search(r":ndf-ref:`([^`]*)$", prefix_before)
        if match:
            partial = match.group(1)
        for tag_id in spec_index.all_ids:
            if tag_id.startswith(partial.upper()) or tag_id.startswith(partial):
                items.append(
                    lsp.CompletionItem(
                        label=tag_id,
                        kind=lsp.CompletionItemKind.Reference,
                        detail="NDF clause",
                    )
                )
        return lsp.CompletionList(is_incomplete=False, items=items)

    # :role: — role completion
    role_match = re.search(r":(\w*)$", prefix_before)
    if role_match:
        partial = role_match.group(1)
        for name, desc in NDF_ROLES:
            if name.startswith(partial):
                items.append(
                    lsp.CompletionItem(
                        label=f":{name}:",
                        kind=lsp.CompletionItemKind.Function,
                        detail=desc,
                        insert_text=f":{name}:`$0`",
                        insert_text_format=lsp.InsertTextFormat.Snippet,
                    )
                )
        return lsp.CompletionList(is_incomplete=False, items=items)

    # .. directive:: — directive completion
    dir_match = re.search(r"\.\.\s+(\w[\w-]*)$", prefix_before)
    if dir_match:
        partial = dir_match.group(1)
        for name, desc in NDF_DIRECTIVES:
            if name.startswith(partial):
                items.append(
                    lsp.CompletionItem(
                        label=f".. {name}::",
                        kind=lsp.CompletionItemKind.Class,
                        detail=desc,
                        insert_text=f".. {name}::\n\t$0",
                        insert_text_format=lsp.InsertTextFormat.Snippet,
                    )
                )
        return lsp.CompletionList(is_incomplete=False, items=items)

    # :field: — meta field completion inside ndf-meta or ndf-option
    if ":ndf-meta::" in line_text or ":ndf-option::" in line_text:
        field_match = re.search(r":(\w[\w-]*)$", prefix_before)
        if field_match:
            partial = field_match.group(1)
            fields = NDF_META_FIELDS if ":ndf-meta::" in line_text else NDF_OPTION_FIELDS
            for f in fields:
                if f.startswith(partial):
                    items.append(
                        lsp.CompletionItem(
                            label=f":{f}:",
                            kind=lsp.CompletionItemKind.Property,
                            detail="NDF meta field",
                        )
                    )
            return lsp.CompletionList(is_incomplete=False, items=items)

    return lsp.CompletionList(is_incomplete=False, items=items)


def main():
    global spec_index
    spec_root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("spec")
    spec_index = SpecIndex(spec_root)
    print(f"NDF LSP: indexed {len(spec_index.definitions)} definitions, "
          f"{len(spec_index.references)} references from {spec_root}", file=sys.stderr)
    server.start_io()


if __name__ == "__main__":
    main()
