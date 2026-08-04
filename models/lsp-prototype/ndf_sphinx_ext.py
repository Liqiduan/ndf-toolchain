"""
NDF Sphinx extension v2 — uses Sphinx XRefRole for :ndf-ref:.

Key change: register :ndf-ref: as a Sphinx cross-reference role
using app.add_crossref_type(), which creates pending_xref nodes
that Esbonio can resolve for Go to Definition.
"""

from docutils import nodes
from docutils.parsers.rst import Directive, directives, roles
from sphinx.roles import XRefRole


class NdfMetaDirective(Directive):
    required_arguments = 0
    optional_arguments = 0
    has_content = False
    option_spec = {
        "kind": directives.unchanged,
        "level": directives.unchanged,
        "layer": directives.unchanged,
        "status": directives.unchanged,
        "since": directives.unchanged,
        "refines": directives.unchanged,
        "depends-on": directives.unchanged,
        "conflicts-with": directives.unchanged,
        "verifies": directives.unchanged,
        "derived-from": directives.unchanged,
        "couples-with": directives.unchanged,
        "blocks": directives.unchanged,
        "affects": directives.unchanged,
        "origin": directives.unchanged,
        "origin-status": directives.unchanged,
        "model": directives.unchanged,
        "date": directives.unchanged,
    }

    def run(self):
        node = nodes.comment("", "")
        node.document = self.state.document
        return [node]


class NdfOptionDirective(Directive):
    required_arguments = 0
    optional_arguments = 0
    has_content = False
    option_spec = {
        "default": directives.unchanged,
        "explore": directives.unchanged,
        "unit": directives.unchanged,
        "couples-with": directives.unchanged,
    }

    def run(self):
        node = nodes.comment("", "")
        node.document = self.state.document
        return [node]


class RationaleDirective(Directive):
    required_arguments = 0
    optional_arguments = 0
    has_content = True

    def run(self):
        node = nodes.comment("", "")
        node.document = self.state.document
        return [node]


def tbd_role(role, rawtext, text, lineno, inliner, options=None, content=None):
    node = nodes.emphasis(rawtext, f"TBD: {text}")
    return [node], []


def dse_role(role, rawtext, text, lineno, inliner, options=None, content=None):
    node = nodes.emphasis(rawtext, f"DSE: {text}")
    return [node], []


def setup(app):
    app.add_directive("ndf-meta", NdfMetaDirective)
    app.add_directive("ndf-option", NdfOptionDirective)
    app.add_directive("rationale", RationaleDirective)

    # Register :ndf-ref: as a Sphinx cross-reference role.
    # This creates pending_xref nodes that Esbonio can resolve
    # for Go to Definition (F12) and completion.
    app.add_crossref_type(
        directivename="ndf-clause",
        rolename="ndf-ref",
        indextemplate="pair: %s; NDF clause",
    )

    # :tbd: and :dse: remain as simple roles (no cross-ref resolution needed)
    roles.register_local_role("tbd", tbd_role)
    roles.register_local_role("dse", dse_role)

    return {"version": "0.2", "parallel_read_safe": True}
