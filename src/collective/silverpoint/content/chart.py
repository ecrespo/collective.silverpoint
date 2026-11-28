"""The Chart type (PLC-Art. 1: a chart is content; PLC-REQ-001, -002, -007, -008)."""

from __future__ import annotations

import json

from plone import api
from plone.dexterity.content import Item
from plone.namedfile.field import NamedBlobFile
from plone.schema import JSONField
from plone.supermodel import model
from zope import schema
from zope.interface import implementer

import silverpoint
from collective.silverpoint import _
from collective.silverpoint.table import TableError, parse_table, table_text

OBJECT = json.dumps({"type": "object"})
APPEARANCE = ("ground", "substrate", "mode", "palette")


class IChart(model.Schema):
    """A silverpoint chart: its table, role mapping, options and appearance."""

    chart = schema.Choice(
        title=_("Chart"),
        description=_("The silverpoint chart to draw."),
        vocabulary="collective.silverpoint.charts",
        default="bar-chart",
    )

    model.fieldset(
        "data", label=_("Data"), fields=["table_file", "table_text", "roles"]
    )
    table_file = NamedBlobFile(
        title=_("Table file"),
        description=_("A CSV or JSON file. It takes precedence over the text below."),
        required=False,
    )
    table_text = schema.Text(
        title=_("Table as text"),
        description=_(
            "The table pasted as CSV (first line: the column names) or JSON."
        ),
        required=False,
    )
    roles = JSONField(
        title=_("Role mapping"),
        description=_(
            'Which column feeds each role, as JSON: {"x": "team", "value": "wins"}.'
        ),
        schema=OBJECT,
        default={},
        required=False,
    )

    model.fieldset(
        "display",
        label=_("Display"),
        fields=["options", "ground", "substrate", "mode", "palette", "data_table"],
    )
    options = JSONField(
        title=_("Options"),
        description=_('The chart\'s options, as JSON: {"orientation": "rows"}.'),
        schema=OBJECT,
        default={},
        required=False,
    )
    ground = schema.Choice(
        title=_("Ground"), vocabulary="collective.silverpoint.grounds", required=False
    )
    substrate = schema.Choice(
        title=_("Substrate"),
        vocabulary="collective.silverpoint.substrates",
        required=False,
    )
    mode = schema.Choice(
        title=_("Mode"), vocabulary="collective.silverpoint.modes", required=False
    )
    palette = schema.Choice(
        title=_("Palette"), vocabulary="collective.silverpoint.palettes", required=False
    )
    data_table = schema.Choice(
        title=_("Data table"),
        description=_(
            "The tabular alternative for assistive technology: hidden, visible or none."
        ),
        vocabulary="collective.silverpoint.data_table",
        required=False,
    )


@implementer(IChart)
class Chart(Item):
    """A Chart item."""


def _defaults() -> dict:
    """PLC-REQ-007: the control panel's appearance, used where a chart sets none."""
    out = {}
    for key in APPEARANCE:
        try:
            value = api.portal.get_registry_record(
                f"collective.silverpoint.{key}", default=""
            )
        except api.exc.InvalidParameterError:
            value = ""
        if value:
            out[key] = value
    return out


def build(
    data: dict, title: str = "", description: str = "", defaults: dict | None = None
) -> silverpoint.Chart:
    """A `silverpoint.Chart` from a Chart's field values; raises TableError or
    SpecError.
    """
    rows = parse_table(data.get("table_text_resolved", data.get("table_text") or ""))
    options = dict(data.get("options") or {})
    for key, value in (
        ("title", title),
        ("description", description),
        ("dataTable", data.get("data_table")),
    ):
        if value and key not in options:
            options[key] = value
    look = {**(defaults or {}), **{k: data[k] for k in APPEARANCE if data.get(k)}}
    return silverpoint.Chart(
        data["chart"], rows, roles=data.get("roles") or {}, options=options, **look
    )


def spec_of(item) -> dict:
    data = {name: getattr(item, name, None) for name in IChart.names()}
    data["table_text_resolved"] = table_text(item)
    chart = build(data, item.Title(), item.Description(), _defaults())
    return {**chart.spec, "id": f"chart-{item.UID()}"}


def validate_chart(data: dict) -> tuple[str, str] | None:
    """PLC-REQ-002: (field at fault, the package's message), or None when the chart
    binds.
    """
    data = dict(data)
    blob = data.get("table_file")
    if blob is not None and getattr(blob, "data", None):
        data["table_text_resolved"] = blob.data.decode("utf-8-sig")
    try:
        build(data)
    except TableError as error:
        return ("table_text", str(error))
    except silverpoint.SpecError as error:
        field = {
            "role": "roles",
            "prop": "options",
            "value": "options",
            "chart": "chart",
        }.get(error.kind, "table_text")
        if error.kind == "value" and getattr(error, "option", "") in APPEARANCE:
            field = error.option
        return (field, str(error))
    return None
