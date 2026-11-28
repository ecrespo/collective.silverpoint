"""A Chart's table (PLC-REQ-001): CSV or JSON, from a file or text, as rows. Numbers are
typed; empty cells are None. Binding, reshaping and validation are the `silverpoint`
package's (PLC-DD-01).
"""

from __future__ import annotations

import csv
import io
import json
import re

NUMBER = re.compile(r"^-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?$")


class TableError(ValueError):
    """The table is missing or unreadable."""


def _cell(text: str):
    text = text.strip()
    if text == "":
        return None
    if NUMBER.match(text):
        number = float(text)
        return (
            int(number)
            if number.is_integer() and "." not in text and "e" not in text.lower()
            else number
        )
    return text


def parse_table(text: str) -> list[dict]:
    source = (text or "").lstrip("\ufeff").strip()
    if not source:
        raise TableError(
            "The chart has no table: give a CSV or JSON file, "
            "or paste the table as text."
        )
    if source[0] in "[{":
        try:
            value = json.loads(source)
        except json.JSONDecodeError as error:
            raise TableError(
                f"The table is not valid JSON: {error.msg} (line {error.lineno})."
            ) from error
        if isinstance(value, list) and all(isinstance(r, dict) for r in value):
            return [dict(r) for r in value]
        if (
            isinstance(value, dict)
            and isinstance(value.get("columns"), list)
            and isinstance(value.get("values"), list)
        ):
            columns = [str(c) for c in value["columns"]]
            return [dict(zip(columns, row, strict=False)) for row in value["values"]]
        raise TableError(
            "A JSON table is a list of rows (objects) or "
            '{"columns": [...], "values": [[...]]}.'
        )
    head = source.splitlines()[0]
    delimiter = max([",", ";", "\t"], key=head.count)
    reader = csv.DictReader(io.StringIO(source), delimiter=delimiter)
    return [
        {k.strip(): _cell(v or "") for k, v in row.items() if k is not None}
        for row in reader
    ]


def table_text(item) -> str:
    blob = getattr(item, "table_file", None)
    if blob is not None and getattr(blob, "data", None):
        return blob.data.decode("utf-8-sig")
    return getattr(item, "table_text", "") or ""
