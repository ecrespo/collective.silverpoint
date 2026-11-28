"""The Classic UI views (PLC-REQ-003..006): the Chart's default view with its fallback
table, @@silverpoint-chart for templates and portlets, the vendored script as a
resource, and the viewlet that writes its tag only on pages that hold a chart.
"""

from __future__ import annotations

import json
from html import escape

from plone import api
from plone.app.layout.viewlets import ViewletBase
from Products.Five.browser import BrowserView
from zope.annotation.interfaces import IAnnotations

import silverpoint
from silverpoint.html import element
from collective.silverpoint.content.chart import IChart, spec_of

FLAG = "collective.silverpoint.has-chart"
SCRIPT = "silverpoint-embed.full.js"


def mark_chart(request) -> None:
    """Asks the viewlet for the script tag on this page."""
    IAnnotations(request)[FLAG] = True


def fallback(spec: dict, title: str, description: str) -> str:
    """PLC-DD-02: the title, the description and the data as a table — what a reader
    without script and a search engine get; the chart replaces it when the script
    runs.
    """
    rows = spec.get("data") or []
    columns = list(dict.fromkeys(k for row in rows for k in row))
    head = "".join(f"<th>{escape(str(c))}</th>" for c in columns)
    body = "".join(
        "<tr>"
        + "".join(
            f"<td>{escape('' if row.get(c) is None else str(row.get(c)))}</td>"
            for c in columns
        )
        + "</tr>"
        for row in rows
    )
    parts = [
        f"<figcaption>{escape(title)}</figcaption>" if title else "",
        f"<p>{escape(description)}</p>" if description else "",
    ]
    if columns:
        parts.append(
            f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"
        )
    return f'<figure class="silverpoint-fallback">{"".join(parts)}</figure>'


def chart_markup(spec: dict, title: str = "", description: str = "") -> str:
    """`<silverpoint-chart shadow>` with the spec in a JSON child (escaped for a script
    context by the package) and the fallback after it. With `shadow` the chart is
    drawn in the element's shadow root, so its light children — the fallback — are no
    longer shown once the script runs.
    """
    tag = element(spec).replace("<silverpoint-chart>", "<silverpoint-chart shadow>", 1)
    return (
        tag.replace(
            "</silverpoint-chart>",
            f"{fallback(spec, title, description)}</silverpoint-chart>",
            1,
        )
        if title or description or spec.get("data")
        else tag
    )


class ChartView(BrowserView):
    """The Chart type's default view."""

    def chart(self) -> str:
        mark_chart(self.request)
        try:
            spec = spec_of(self.context)
        except (silverpoint.SpecError, ValueError):
            return fallback({}, self.context.Title(), self.context.Description())
        return chart_markup(spec, self.context.Title(), self.context.Description())


class EmbedView(BrowserView):
    """PLC-REQ-005: ``context.restrictedTraverse('@@silverpoint-chart')(uid=…)`` or
    ``(spec={…})``.
    """

    def __call__(self, uid: str | None = None, spec: dict | str | None = None) -> str:
        uid = uid or self.request.form.get("uid")
        if spec is not None:
            mark_chart(self.request)
            return chart_markup(json.loads(spec) if isinstance(spec, str) else spec)
        item = api.content.get(UID=uid) if uid else None
        if item is None or not IChart.providedBy(item):
            return ""
        mark_chart(self.request)
        return ChartView(item, self.request).chart()


class ScriptView(BrowserView):
    """The vendored standalone script, from `silverpoint.static_path()`, cacheable for
    good (its URL carries the version).
    """

    def __call__(self) -> bytes:
        response = self.request.response
        response.setHeader("Content-Type", "text/javascript; charset=utf-8")
        response.setHeader("Cache-Control", "public, max-age=31536000, immutable")
        response.setHeader("X-Content-Type-Options", "nosniff")
        return (silverpoint.static_path() / SCRIPT).read_bytes()


class ScriptViewlet(ViewletBase):
    """PLC-REQ-004, PLC-REQ-006: the script's tag — same origin, with its integrity,
    deferred, no inline code — only on pages that hold a chart.
    """

    def available(self) -> bool:
        return IChart.providedBy(self.context) or bool(
            IAnnotations(self.request).get(FLAG)
        )

    def render(self) -> str:
        if not self.available():
            return ""
        integrity = json.loads(
            (silverpoint.static_path() / "integrity.json").read_text()
        )[SCRIPT]
        portal = api.portal.get().absolute_url()
        url = f"{portal}/@@silverpoint-script.js?v={silverpoint.SILVERPOINT_VERSION}"
        attributes = f'integrity="{integrity}" defer crossorigin="anonymous"'
        return f'<script src="{escape(url)}" {attributes}></script>'
