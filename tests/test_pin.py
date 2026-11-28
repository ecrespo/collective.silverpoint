"""H-2, PLC-DD-01: the engine is one pinned version of one silverpoint line — the pin in
`pyproject.toml` is the `silverpoint` that runs, and it comes from PyPI, not from git.
"""

import re
from pathlib import Path

import silverpoint

ROOT = Path(__file__).resolve().parents[1]


def test_the_pin_is_the_installed_silverpoint():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    pins = re.findall(r'^\s*"(silverpoint\b[^"]*)",?\s*$', text, re.M)
    assert pins == [f"silverpoint=={silverpoint.__version__}"]


def test_silverpoint_is_not_taken_from_git():
    text = (ROOT / "mx.ini").read_text(encoding="utf-8")
    assert re.search(r"^\[silverpoint\]", text, re.M) is None


def test_the_classifiers_name_the_plone_versions_ci_tests():
    """PLC-D5: the Plone versions declared are the ones the CI matrix runs."""
    workflow = (ROOT / ".github" / "workflows" / "main.yml").read_text(encoding="utf-8")
    matrix = re.search(r"plone-version: \[([^\]]+)\]", workflow).group(1)
    tested = set(re.findall(r"'(\d+\.\d+)-latest'", matrix))
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    declared = set(re.findall(r'"Framework :: Plone :: (\d+\.\d+)"', text))
    assert declared == tested
