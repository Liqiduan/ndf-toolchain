import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

project = "ndf-toolchain"
extensions = ["ndf_sphinx_ext", "myst_parser"]
master_doc = "index"
exclude_patterns = ["_build"]
