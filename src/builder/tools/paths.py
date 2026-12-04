"""Shared paths for the curated build tree."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
TWEAK_DIR = REPO_ROOT / "output" / "patches" / "model-cycles_OS1.13"
