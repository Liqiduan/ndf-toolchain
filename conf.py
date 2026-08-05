import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

project = "ndf-toolchain"
extensions = ["ndf_sphinx_ext"]
master_doc = "index"
exclude_patterns = ["_build"]


def _patch_esbonio_case_insensitive():
    """
    Monkey-patch Esbonio ObjectsProvider to support case-insensitive :ref: lookup.

    Sphinx lowercases label names when storing them in its internal database,
    but Esbonio queries with the raw (possibly uppercase) target text from the
    document. This patch normalizes the target to lowercase before querying,
    matching Sphinx's storage convention.
    """
    try:
        from esbonio.server.features.sphinx_support import roles as _roles

        _orig_find_def = _roles.ObjectsProvider.find_target_definition
        _orig_hover = _roles.ObjectsProvider.hover_target
        _orig_intersphinx = _roles.ObjectsProvider._resolve_intersphinx_link

        async def _patched_find_def(self, context, target, *, obj_types=None, projects=None, **kw):
            if obj_types and any(t.startswith("std:") and t.endswith(":label") for t in obj_types):
                target = target.lower()
            return await _orig_find_def(self, context, target, obj_types=obj_types, projects=projects, **kw)

        async def _patched_hover(self, context, target, *, obj_types=None, projects=None, **kw):
            if obj_types and any(t.startswith("std:") and t.endswith(":label") for t in obj_types):
                target = target.lower()
            return await _orig_hover(self, context, target, obj_types=obj_types, projects=projects, **kw)

        async def _patched_intersphinx(self, context, target, obj_types, projects):
            if any(t.startswith("std:") and t.endswith(":label") for t in obj_types):
                target = target.lower()
            return await _orig_intersphinx(self, context, target, obj_types, projects)

        _roles.ObjectsProvider.find_target_definition = _patched_find_def
        _roles.ObjectsProvider.hover_target = _patched_hover
        _roles.ObjectsProvider._resolve_intersphinx_link = _patched_intersphinx
    except Exception:
        pass


_patch_esbonio_case_insensitive()
