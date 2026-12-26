"""Configure Sphinx configuration."""

import os
import sys
from datetime import datetime
from typing import Any

# Insert the parent directory into the path
sys.path.insert(0, os.path.abspath(".."))  # noqa: PTH100  # Sphinx config, left as is

extensions = [
    "palewire",
    "myst_parser",
]
source_suffix = {".md": "markdown"}
master_doc = "index"

project = "nws-aurora"
year = datetime.now().year  # noqa: DTZ005  # Sphinx config, only the year is used
copyright = f"{year} palewire"

exclude_patterns = ["_build"]

html_theme = "palewire"
html_baseurl = f"https://palewi.re/docs/{project}/"
html_theme_options: dict[str, Any] = {
    "nosidebar": True,
}
pygments_style = "sphinx"
