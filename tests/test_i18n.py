"""PLC-REQ-009 (PLC-T-07): the add-on's strings, English and Spanish."""

import re
from pathlib import Path

LOCALES = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "collective"
    / "silverpoint"
    / "locales"
)


def entries(path):
    text = path.read_text(encoding="utf-8")
    return dict(re.findall(r'^msgid "(.+)"\nmsgstr "(.*)"$', text, re.M))


def test_every_message_has_spanish():
    pot = set(
        re.findall(
            r'^msgid "(.+)"$',
            (LOCALES / "collective.silverpoint.pot").read_text(encoding="utf-8"),
            re.M,
        )
    )
    es = entries(LOCALES / "es" / "LC_MESSAGES" / "collective.silverpoint.po")
    assert len(pot) > 20
    assert sorted(m for m in pot if not es.get(m)) == []
