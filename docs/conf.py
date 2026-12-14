import os
import sys
sys.path.insert(0, os.path.abspath(".."))

project = "SPACE HOP"
author = "Команда проекта"
extensions = ["sphinx.ext.autodoc"]
templates_path = ["_templates"]
exclude_patterns = ["_build"]
html_theme = "alabaster"
