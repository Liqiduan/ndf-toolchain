import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

project = "ctags-test"
extensions = ["ndf_sphinx_ext"]
master_doc = "index"
exclude_patterns = ["_build"]
