# `collective.silverpoint` — Technical design

> Split from `specs/spec-pack.md` (silverpoint feature-007, `repositories/`), content unchanged.

## Design decisions

- **PLC-DD-01 — Depend on `silverpoint`.** Spec building, validation, reshapes and the script all
  come from it (H-1, H-2: the pin is its version in `pyproject.toml`). This add-on adds Plone's
  content model and templates.
- **PLC-DD-02 — The table as the fallback.** A Classic UI page is server-rendered: the data's HTML
  table is honest content for a reader without script and for search, and the custom element
  replaces it. The static chart picture is not available on the server (silverpoint DD-069).
- **PLC-DD-03 — Vocabularies generated at import.** The chart vocabulary and per-chart role and
  option schemas are built from `silverpoint.catalog` when the add-on loads, not written to disk:
  the catalog is already pinned data inside the dependency (H-3 holds without a generated file).
