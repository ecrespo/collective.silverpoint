"""PLC-REQ-001, PLC-REQ-002, PLC-REQ-007, PLC-REQ-008, PLC-DD-03 (PLC-T-02, -03, -06)."""

import json

import pytest
from plone import api
from plone.namedfile.file import NamedBlobFile
from zope.component import getUtility
from zope.schema.interfaces import IVocabularyFactory

import silverpoint
from collective.silverpoint.content.chart import IChart, spec_of, validate_chart

BINDABLE = [c for c in silverpoint.catalog["charts"] if c["binding"] != "none"]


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
            table_text="team,wins\nA,12\nB,9\nC,15\n",
            roles={"x": "team", "value": "wins"},
            options={"orientation": "rows"},
        )
    return item


class TestType:
    def test_fti(self, portal):
        fti = portal.portal_types.getTypeInfo("Chart")
        assert fti is not None
        assert fti.title == "Chart"
        assert fti.schema == "collective.silverpoint.content.chart.IChart"

    def test_fields(self):
        names = set(IChart.names())
        assert {
            "chart",
            "table_file",
            "table_text",
            "roles",
            "options",
            "ground",
            "substrate",
            "mode",
            "palette",
            "data_table",
        } <= names

    def test_chart_vocabulary_from_the_catalog_grouped_by_family(self, portal):
        vocabulary = getUtility(IVocabularyFactory, "collective.silverpoint.charts")(
            portal
        )
        tokens = [t.token for t in vocabulary]
        assert sorted(tokens) == sorted(c["slug"] for c in BINDABLE)
        assert vocabulary.getTerm("line-chart").title == "Lines · Line chart"
        families = [vocabulary.getTerm(t).title.split(" · ")[0] for t in tokens]
        assert families == sorted(families, key=families.index)  # contiguous groups

    def test_appearance_vocabularies(self, portal):
        grounds = getUtility(IVocabularyFactory, "collective.silverpoint.grounds")(
            portal
        )
        assert [t.token for t in grounds] == ["silverpoint", "cyanotype"]


class TestSpec:
    def test_spec_from_the_item(self, chart):
        spec = spec_of(chart)
        assert spec["chart"] == "bar-chart"
        assert spec["data"] == [
            {"team": "A", "wins": 12},
            {"team": "B", "wins": 9},
            {"team": "C", "wins": 15},
        ]
        assert spec["props"]["title"] == "Wins per team"
        assert spec["props"]["orientation"] == "rows"

    def test_table_file_csv_and_json(self, chart):
        chart.table_text = ""
        chart.table_file = NamedBlobFile(
            data=json.dumps([{"team": "X", "wins": 1}]).encode(),
            filename="t.json",
            contentType="application/json",
        )
        assert spec_of(chart)["data"] == [{"team": "X", "wins": 1}]

    def test_control_panel_defaults_where_the_chart_sets_none(self, chart):
        api.portal.set_registry_record("collective.silverpoint.ground", "cyanotype")
        assert spec_of(chart)["ground"] == "cyanotype"
        chart.ground = "silverpoint"
        assert spec_of(chart)["ground"] == "silverpoint"


class TestValidation:
    @pytest.mark.parametrize(
        ("data", "field", "message"),
        [
            (
                {
                    "chart": "bar-chart",
                    "table_text": "team,wins\nA,1",
                    "roles": {"x": "team"},
                },
                "roles",
                "value",
            ),
            (
                {
                    "chart": "bar-chart",
                    "table_text": "team,wins\nA,1",
                    "roles": {"x": "team", "value": "draws"},
                },
                "roles",
                "draws",
            ),
            (
                {
                    "chart": "bar-chart",
                    "table_text": "team,wins\nA,1",
                    "roles": {"x": "team", "value": "wins"},
                    "options": {"orientation": "diagonal"},
                },
                "options",
                "orientation",
            ),
            (
                {
                    "chart": "bar-chart",
                    "table_text": "",
                    "roles": {"x": "team", "value": "wins"},
                },
                "table_text",
                "table",
            ),
        ],
    )
    def test_errors_name_the_field_at_fault(self, data, field, message):
        problem = validate_chart(data)
        assert problem is not None
        assert problem[0] == field
        assert message in problem[1]

    def test_a_valid_chart_passes(self):
        assert (
            validate_chart({
                "chart": "bar-chart",
                "table_text": "team,wins\nA,1",
                "roles": {"x": "team", "value": "wins"},
            })
            is None
        )


class TestRest:
    def test_serialised_with_its_spec(self, chart, http_request):
        from plone.restapi.interfaces import ISerializeToJson
        from zope.component import getMultiAdapter

        data = getMultiAdapter((chart, http_request), ISerializeToJson)()
        assert data["silverpoint_spec"]["chart"] == "bar-chart"
        assert data["silverpoint_spec"]["props"]["xKey"] == "team"
