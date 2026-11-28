# `collective.silverpoint` — Prd

> Split from `specs/spec-pack.md` (silverpoint feature-007, `repositories/`), content unchanged.

## Scope

**In:** a *Chart* content type with a Classic UI view, a reusable view for templates, the script as
a registered resource. **Out:** a Volto block (that is `volto-silverpoint`); a TinyMCE plugin; live
external data sources.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| PLC-REQ-001 | THE ADD-ON SHALL install a Dexterity type *Chart* with fields: chart (a vocabulary from the pinned host catalog, grouped by family), table (a CSV or JSON file, or text), role mapping, options, ground, substrate, mode, palette, and the common view options. | MUST |
| PLC-REQ-002 | THE EDIT FORM SHALL validate the role mapping and options against the chosen chart with the `silverpoint` package, showing its `SpecError` message on the field at fault. | MUST |
| PLC-REQ-003 | THE TYPE'S default view SHALL render a `<silverpoint-chart>` with the spec in a JSON child and, as its fallback content, the title, the description and the data as an HTML table, which the chart replaces when the script runs. | MUST |
| PLC-REQ-004 | THE ADD-ON SHALL register the vendored script from `silverpoint.static_path()` as a resource loaded only on pages that hold a chart. | MUST |
| PLC-REQ-005 | THE ADD-ON SHALL provide a browser view `@@silverpoint-chart` that renders a chart for a *Chart* item's UID or for a spec passed by a template, so that a page template or a portlet embeds one with a single call. | MUST |
| PLC-REQ-006 | THE MARKUP SHALL work under Plone's default Content-Security-Policy settings with no inline script. | MUST |
| PLC-REQ-007 | THE ADD-ON SHALL provide control-panel defaults for ground, substrate, mode and palette, used where a chart sets none. | SHOULD |
| PLC-REQ-008 | THE *Chart* TYPE SHALL be serialised by `plone.restapi` with its spec, so that a Volto site shows it through `volto-silverpoint`. | SHOULD |
| PLC-REQ-009 | THE ADD-ON'S strings SHALL be translatable (`collective.silverpoint` domain), English and Spanish shipped. | MUST |
| PLC-REQ-010 | CI SHALL run install and uninstall tests, a functional test of the view's markup, and a browser test that reads the chart by keyboard on a Classic UI page. | MUST |
