"""PLC-REQ-003..006 (PLC-T-04, PLC-T-05): the default view and @@silverpoint-chart, in markup."""

import re

import pytest
import silverpoint
import transaction
from plone import api
from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD


@pytest.fixture
def chart(portal):
    with api.env.adopt_roles(["Manager"]):
        item = api.content.create(
            container=portal,
            type="Chart",
            id="wins",
            title="Wins per team",
            description="Season 2026",
            chart="bar-chart",
            table_text="team,wins\nA,12\nB,<9>\n",
            roles={"x": "team", "value": "wins"},
        )
        api.content.transition(obj=item, transition="publish")
        page = api.content.create(
            container=portal, type="Document", id="page", title="A page"
        )
    return item, page


class TestDefaultView:
    def test_element_with_json_child_and_fallback_table(self, chart):
        item, _ = chart
        html = item.restrictedTraverse("@@view")()
        element = re.search(
            r"<silverpoint-chart shadow>.*?</silverpoint-chart>", html, re.S
        ).group(0)
        assert '<script type="application/json">{"chart":"bar-chart"' in element
        assert "<figcaption>Wins per team</figcaption>" in element
        assert "<p>Season 2026</p>" in element
        assert "<th>team</th>" in element and "<td>A</td>" in element
        assert "&lt;9&gt;" in element  # the fallback escapes cells
        assert (
            "\\u003c9\\u003e" in element
        )  # the JSON child escapes for a script context

    def test_script_loaded_only_where_a_chart_is(self, chart):
        item, page = chart
        # one request per page: the page without a chart first, then the chart
        assert "@@silverpoint-script.js" not in page.restrictedTraverse("@@view")()
        assert "@@silverpoint-script.js" in item.restrictedTraverse("@@view")()

    def test_no_inline_script(self, chart):
        item, _ = chart
        html = item.restrictedTraverse("@@view")()
        element = re.search(
            r"<silverpoint-chart shadow>.*?</silverpoint-chart>", html, re.S
        ).group(0)
        assert (
            re.search(r"<script(?![^>]*type=\"application/json\")[^>]*>[^<]", element)
            is None
        )
        assert 'style="' not in element


class TestEmbedView:
    def test_by_uid(self, chart, portal):
        item, _ = chart
        html = portal.restrictedTraverse("@@silverpoint-chart")(uid=item.UID())
        assert (
            html.startswith("<silverpoint-chart shadow>")
            and '"chart":"bar-chart"' in html
        )

    def test_by_spec_from_a_template(self, portal):
        html = portal.restrictedTraverse("@@silverpoint-chart")(
            spec={"chart": "orbit-chart"}
        )
        assert (
            html
            == '<silverpoint-chart shadow><script type="application/json">{"chart":"orbit-chart"}</script></silverpoint-chart>'
        )

    def test_unknown_uid_is_empty(self, portal):
        assert portal.restrictedTraverse("@@silverpoint-chart")(uid="nope") == ""


class TestScriptResource:
    def test_the_vendored_script_is_served_with_its_integrity(
        self, functional_portal, browser_factory
    ):
        browser = browser_factory()
        browser.open(f"{functional_portal.absolute_url()}/@@silverpoint-script.js")
        assert browser.headers["Content-Type"].startswith("text/javascript")
        assert "immutable" in browser.headers["Cache-Control"]
        assert browser.contents.startswith("/*! @silverpoint/embed")

    def test_the_view_page_carries_the_script_tag(
        self, functional_portal, browser_factory
    ):
        with api.env.adopt_roles(["Manager"]):
            api.content.create(
                container=functional_portal,
                type="Chart",
                id="c",
                title="C",
                chart="bar-chart",
                table_text="a,b\nx,1",
                roles={"x": "a", "value": "b"},
            )
        transaction.commit()
        browser = browser_factory()
        browser.addHeader(
            "Authorization", f"Basic {SITE_OWNER_NAME}:{SITE_OWNER_PASSWORD}"
        )
        browser.open(f"{functional_portal.absolute_url()}/c")
        version = re.escape(silverpoint.SILVERPOINT_VERSION)
        assert re.search(
            rf'<script src="[^"]*/@@silverpoint-script\.js\?v={version}" integrity="sha384-[^"]+" defer',
            browser.contents,
        )
