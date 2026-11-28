# `collective.silverpoint` — Constitution

> Split from `specs/spec-pack.md` (silverpoint feature-007, `repositories/`), content unchanged.

## Constitution

H-1..H-8, and:

- **PLC-Art. 1 — A chart is content.** Its table, role mapping, options and appearance are fields
  with workflow, permissions, versioning and search, like any other content.
- **PLC-Art. 2 — Installs and uninstalls cleanly.** GenericSetup profiles for both; uninstalling
  leaves no registry record, resource or type behind.
- **PLC-Art. 3 — Licence boundary.** GPL-2.0 code lives here only. Nothing is copied from this
  repository into an MIT one.

Stack: Cookieplone's backend add-on template; Plone 6.0 and 6.1+ (Classic UI); Python as those
support; `plone.app.testing`; `pytest`.

## Identity

| Field | Value |
|---|---|
| **Repository** | `github.com/ecrespo/collective.silverpoint` |
| **Published as** | PyPI `collective.silverpoint` |
| **Licence** | GPL-2.0-only (it imports Plone's backend; the convention of Plone backend add-ons) |
| **Description** | Plone Classic UI add-on: silverpoint charts as content and in templates. |
| **Draws with** | PyPI `silverpoint` (MIT), which vendors the standalone file |
| **Wave** | 3 |
| **Ids** | `PLC-REQ-nnn`, `PLC-DD-nn`, `PLC-T-nn` |
| **Status** | `APPROVED` gate-1 pack, 2026-11-20 (user decision); re-read against the released API in T-328 |
