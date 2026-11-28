"""Vocabularies built from `silverpoint.catalog` when the add-on loads (PLC-DD-03)."""

from zope.interface import provider
from zope.schema.interfaces import IVocabularyFactory
from zope.schema.vocabulary import SimpleTerm
from zope.schema.vocabulary import SimpleVocabulary

import silverpoint

FAMILY_ORDER = [
    "bars",
    "lines",
    "areas",
    "points-grids",
    "radial",
    "distributions-comparisons",
    "hierarchies-dimensions",
    "flows",
    "fields-networks",
]


def _family(name: str) -> str:
    text = name.replace("-", " ")
    return text[:1].upper() + text[1:]


def _vocabulary(items):
    return SimpleVocabulary([SimpleTerm(value=v, token=v, title=t) for v, t in items])


@provider(IVocabularyFactory)
def charts(context=None):
    bindable = [c for c in silverpoint.catalog["charts"] if c["binding"] != "none"]
    bindable.sort(key=lambda c: (FAMILY_ORDER.index(c["family"]), c["title"]))
    return _vocabulary(
        (c["slug"], f"{_family(c['family'])} · {c['title']}") for c in bindable
    )


@provider(IVocabularyFactory)
def grounds(context=None):
    return _vocabulary(
        (g["name"], g["label"]) for g in silverpoint.catalog["appearance"]["grounds"]
    )


@provider(IVocabularyFactory)
def substrates(context=None):
    seen = {}
    for ground in silverpoint.catalog["appearance"]["grounds"]:
        for s in ground["substrates"]:
            seen.setdefault(s["name"], s["label"])
    return _vocabulary(seen.items())


@provider(IVocabularyFactory)
def modes(context=None):
    return _vocabulary(
        (m["name"], m["label"]) for m in silverpoint.catalog["appearance"]["modes"]
    )


@provider(IVocabularyFactory)
def palettes(context=None):
    return _vocabulary(
        (p["name"], p["label"]) for p in silverpoint.catalog["appearance"]["palettes"]
    )


@provider(IVocabularyFactory)
def data_table(context=None):
    option = next(o for o in silverpoint.catalog["common"] if o["name"] == "dataTable")
    return _vocabulary((v, v.capitalize()) for v in option["values"])
