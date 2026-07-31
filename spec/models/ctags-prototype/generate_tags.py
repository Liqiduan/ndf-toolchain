"""
NDF ctags prototype — generate tags file for IDE navigation.

Generates a ctags-format file from the NDF spec tree, enabling:
- Go to Definition: from :ndf-ref:`ID` to .. _ID: target
- Find All References: from .. _ID: to all :ndf-ref:`ID` occurrences

Usage:
    python generate_tags.py [--spec-root PATH] [--output FILE]

Output format: Universal CTags --excmd=pattern --fields=+nneK --extras=+r
"""

import re
import sys
from pathlib import Path


TARGET_RE = re.compile(r'^\.\.\s+_([A-Z0-9_-]+):', re.MULTILINE)
NDF_REF_RE = re.compile(r':ndf-ref:`(?:[^<`]*<)?([A-Z0-9_-]+)`', re.MULTILINE)
META_EDGE_RE = re.compile(
    r'^\s+:(refines|depends-on|conflicts-with|verifies|derived-from|couples-with|blocks|affects):\s+(.+)',
    re.MULTILINE,
)


def find_rst_files(spec_root: Path) -> list[Path]:
    return sorted(p for p in spec_root.rglob("*.rst") if p.is_file())


def line_of_offset(text: str, offset: int) -> int:
    return text[:offset].count("\n") + 1


def parse_file(filepath: Path, spec_root: Path) -> dict:
    text = filepath.read_text(encoding="utf-8")
    rel = filepath.relative_to(spec_root)
    definitions = []
    references = []

    for m in TARGET_RE.finditer(text):
        tag_id = m.group(1)
        line = line_of_offset(text, m.start())
        pattern = m.group(0).rstrip()
        definitions.append({
            "id": tag_id,
            "file": str(rel).replace("\\", "/"),
            "line": line,
            "pattern": pattern,
            "kind": "d",
        })

    for m in NDF_REF_RE.finditer(text):
        tag_id = m.group(1)
        line = line_of_offset(text, m.start())
        references.append({
            "id": tag_id,
            "file": str(rel).replace("\\", "/"),
            "line": line,
            "kind": "r",
        })

    for m in META_EDGE_RE.finditer(text):
        edge_type = m.group(1)
        ids_str = m.group(2).strip()
        for tag_id in re.split(r'[,\s]+', ids_str):
            if tag_id and re.match(r'[A-Z0-9_-]+', tag_id):
                line = line_of_offset(text, m.start())
                references.append({
                    "id": tag_id,
                    "file": str(rel).replace("\\", "/"),
                    "line": line,
                    "kind": "r",
                })

    return {"definitions": definitions, "references": references}


def generate_tags(spec_root: Path, output: Path):
    rst_files = find_rst_files(spec_root)
    all_defs = []
    all_refs = []

    for f in rst_files:
        result = parse_file(f, spec_root)
        all_defs.extend(result["definitions"])
        all_refs.extend(result["references"])

    lines = [
        "!_TAG_FILE_FORMAT\t2",
        "!_TAG_FILE_SORTED\t1",
        "!_TAG_OUTPUT_MODE\tu-ctags",
        "!_TAG_PROGRAM_NAME\tndf-tags-prototype",
        "!_TAG_PROGRAM_VERSION\t0.1",
    ]

    entries = []
    for d in all_defs:
        entries.append(
            f"{d['id']}\t{d['file']}\t/^{d['pattern']}$/;\"\t{d['kind']}\tline:{d['line']}\tlanguage:Rst"
        )

    for r in all_refs:
        entries.append(
            f"{r['id']}\t{r['file']}\t/^:ndf-ref:.*$/;\"\t{r['kind']}\tline:{r['line']}\tlanguage:Rst"
        )

    entries.sort(key=lambda e: e.split("\t")[0])

    lines.extend(entries)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Generated {output} with {len(all_defs)} definitions and {len(all_refs)} references")


def main():
    spec_root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("spec")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else spec_root / ".tags"

    if not (spec_root / "ndf.yaml").exists():
        print(f"Error: {spec_root / 'ndf.yaml'} not found", file=sys.stderr)
        sys.exit(1)

    generate_tags(spec_root, output)


if __name__ == "__main__":
    main()
