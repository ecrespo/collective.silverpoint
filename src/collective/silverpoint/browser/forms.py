"""PLC-REQ-002: the Chart's add and edit forms validate the role mapping, options and
table with the `silverpoint` package and show its message on the field at fault.
"""

from __future__ import annotations

from plone.dexterity.browser import add
from plone.dexterity.browser import edit
from z3c.form import button
from z3c.form.interfaces import IErrorViewSnippet
from zope.component import getMultiAdapter
from zope.interface import Invalid

from collective.silverpoint import _
from collective.silverpoint.content.chart import validate_chart


def _check(form, data: dict) -> bool:
    """Validates the chart; on a problem, puts the message on the field at fault (which
    may sit in a fieldset group) and returns False so the form is shown again instead
    of saved.
    """
    context = getattr(form, "context", None)
    editing = getattr(context, "portal_type", None) == "Chart"
    names = (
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
    )
    current = {
        name: data[name]
        if name in data
        else (getattr(context, name, None) if editing else None)
        for name in names
    }
    problem = validate_chart(current)
    if problem is None:
        return True
    field, message = problem
    owners = [form, *getattr(form, "groups", ())]
    owner = next((g for g in owners if field in g.widgets), None) or next(
        g for g in owners if "chart" in g.widgets
    )
    widget = owner.widgets[field if field in owner.widgets else "chart"]
    error = Invalid(message)
    snippet = getMultiAdapter(
        (error, form.request, widget, widget.field, form, context), IErrorViewSnippet
    )
    snippet.update()
    widget.error = snippet
    owner.widgets.errors = (*owner.widgets.errors, snippet)
    form.status = form.formErrorsMessage
    return False


class AddForm(add.DefaultAddForm):
    portal_type = "Chart"

    @button.buttonAndHandler(_("Save"), name="save")
    def handleAdd(self, action):
        data, errors = self.extractData()
        if not errors and not _check(self, data):
            return None
        return add.DefaultAddForm.handleAdd(self, action)

    @button.buttonAndHandler(_("Cancel"), name="cancel")
    def handleCancel(self, action):
        return add.DefaultAddForm.handleCancel(self, action)


class AddView(add.DefaultAddView):
    form = AddForm


class EditForm(edit.DefaultEditForm):
    @button.buttonAndHandler(_("Save"), name="save")
    def handleApply(self, action):
        data, errors = self.extractData()
        if not errors and not _check(self, data):
            return None
        return edit.DefaultEditForm.handleApply(self, action)

    @button.buttonAndHandler(_("Cancel"), name="cancel")
    def handleCancel(self, action):
        return edit.DefaultEditForm.handleCancel(self, action)
