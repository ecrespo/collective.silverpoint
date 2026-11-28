"""PLC-REQ-006, PLC-REQ-010, H-5 (PLC-T-08): a Classic UI page with a chart, in Chromium — drawn by
the vendored script, read by keyboard, the script from the site's own origin, no inline script of ours."""

import os

import pytest
import transaction
from chromium import need_chromium
from plone import api

try:
    from playwright import sync_api
except ImportError:
    sync_api = None


@pytest.fixture
def published_chart(functional_portal):
    with api.env.adopt_roles(["Manager"]):
        item = api.content.create(
            container=functional_portal,
            type="Chart",
            id="wins",
            title="Wins per team",
            description="Season 2026",
            chart="bar-chart",
            table_text="team,wins\nA,12\nB,9\nC,15",
            roles={"x": "team", "value": "wins"},
        )
        api.content.transition(obj=item, transition="publish")
    transaction.commit()
    return item


def test_chart_reads_by_keyboard_on_a_classic_ui_page(published_chart):
    url = published_chart.absolute_url()
    origin = url.split("/plone")[0]
    if sync_api is None:
        need_chromium("no Chromium: playwright is not installed")
    with sync_api.sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(
                executable_path=os.environ.get("SP_CHROMIUM") or None
            )
        except Exception as error:
            need_chromium(f"no Chromium: {str(error).splitlines()[0]}")
        page = browser.new_page()
        scripts = []
        page.on(
            "request",
            lambda r: scripts.append(r.url) if r.resource_type == "script" else None,
        )
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        root = page.locator("silverpoint-chart .sp-root")
        root.wait_for(timeout=15_000)
        assert page.locator("silverpoint-chart .silverpoint-fallback").is_hidden()
        root.focus()
        live = page.locator("silverpoint-chart .sp-live")
        sync_api.expect(live).not_to_have_text("")
        first = live.text_content()
        page.keyboard.press("ArrowRight")
        sync_api.expect(live).not_to_have_text(first or "")
        ours = [s for s in scripts if "silverpoint" in s]
        assert ours and all(s.startswith(origin) for s in ours)
        assert errors == []
        browser.close()
