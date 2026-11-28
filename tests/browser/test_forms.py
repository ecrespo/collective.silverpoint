"""PLC-REQ-002 (PLC-T-03): the add form shows the package's message on the field at fault."""

import transaction
from plone.app.testing import SITE_OWNER_NAME
from plone.app.testing import SITE_OWNER_PASSWORD


def add_form(browser_factory, portal):
    browser = browser_factory()
    browser.handleErrors = True
    browser.addHeader("Authorization", f"Basic {SITE_OWNER_NAME}:{SITE_OWNER_PASSWORD}")
    browser.open(f"{portal.absolute_url()}/++add++Chart")
    browser.getControl(name="form.widgets.IDublinCore.title").value = "Wins"
    browser.getControl(name="form.widgets.table_text").value = "team,wins\nA,12\nB,9"
    return browser


def test_a_missing_column_is_reported_on_the_role_mapping(
    functional_portal, browser_factory
):
    transaction.commit()
    browser = add_form(browser_factory, functional_portal)
    browser.getControl(
        name="form.widgets.roles"
    ).value = '{"x": "team", "value": "draws"}'
    browser.getControl(name="form.buttons.save").click()
    assert "++add++Chart" in browser.url
    assert 'no column "draws"' in browser.contents
    field = browser.contents.split('id="formfield-form-widgets-roles"')[1][:1500]
    assert "draws" in field  # the message sits on the field at fault


def test_a_valid_chart_is_added(functional_portal, browser_factory):
    transaction.commit()
    browser = add_form(browser_factory, functional_portal)
    browser.getControl(
        name="form.widgets.roles"
    ).value = '{"x": "team", "value": "wins"}'
    browser.getControl(name="form.buttons.save").click()
    assert browser.url.rstrip("/").removesuffix("/view").endswith("/wins")
    assert "<silverpoint-chart shadow" in browser.contents
