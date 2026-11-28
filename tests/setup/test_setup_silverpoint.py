"""PLC-Art. 2 (PLC-T-08): install leaves the type and records; uninstall removes them all."""

from plone import api

from collective.silverpoint import PACKAGE_NAME


def test_installed_type_and_records(portal):
    assert "Chart" in portal.portal_types.objectIds()
    assert api.portal.get_registry_record("collective.silverpoint.ground") is None


def test_uninstall_leaves_nothing(portal, installer):
    installer.uninstall_product(PACKAGE_NAME)
    assert "Chart" not in portal.portal_types.objectIds()
    registry = portal.portal_registry
    assert [k for k in registry.records if k.startswith("collective.silverpoint")] == []
