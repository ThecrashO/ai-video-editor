"""Orange Shine Talking Head pipeline. Shares config, timing and anchor helpers with edit/."""
import os
import sys

STYLE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if STYLE_DIR not in sys.path:
    sys.path.insert(0, STYLE_DIR)  # makes the `edit` package importable from any folder
