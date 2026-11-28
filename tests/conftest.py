from collective.silverpoint.testing import ACCEPTANCE_TESTING
from collective.silverpoint.testing import FUNCTIONAL_TESTING
from collective.silverpoint.testing import INTEGRATION_TESTING
from pytest_plone import fixtures_factory


pytest_plugins = ["pytest_plone"]


globals().update(
    fixtures_factory((
        (ACCEPTANCE_TESTING, "acceptance"),
        (FUNCTIONAL_TESTING, "functional"),
        (INTEGRATION_TESTING, "integration"),
    ))
)


import pytest  # noqa: E402


@pytest.fixture
def browser_factory(functional_app):
    """A zope.testbrowser on the functional layer's app."""
    from plone.testing.zope import Browser

    def factory():
        browser = Browser(functional_app)
        browser.handleErrors = False
        return browser

    return factory
