"""PLC-REQ-007: the control panel's appearance defaults, used where a chart sets
none."""

from plone.app.registry.browser.controlpanel import ControlPanelFormWrapper
from plone.app.registry.browser.controlpanel import RegistryEditForm
from zope import schema
from zope.interface import Interface

from collective.silverpoint import _


class ISilverpointSettings(Interface):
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


class SettingsEditForm(RegistryEditForm):
    schema = ISilverpointSettings
    schema_prefix = "collective.silverpoint"
    label = _("Silverpoint charts")
    description = _("The appearance a chart takes when it sets none.")


class SettingsPanel(ControlPanelFormWrapper):
    form = SettingsEditForm
