# `collective.silverpoint` — Tasks

> Split from `specs/spec-pack.md` (silverpoint feature-007, `repositories/`), content unchanged.

## Tasks

- [x] **PLC-T-01** Split this pack into `specs/`; `CLAUDE.md`; generate with Cookieplone's backend add-on template. Stop for review. *H-7*
- [x] **PLC-T-02** The type, its schema and vocabularies. *PLC-REQ-001, PLC-DD-03*
- [x] **PLC-T-03** Form validation. *PLC-REQ-002*
- [x] **PLC-T-04** The resource registration and the default view with its fallback table. *PLC-REQ-003, PLC-REQ-004, PLC-REQ-006*
- [x] **PLC-T-05** `@@silverpoint-chart`. *PLC-REQ-005*
- [x] **PLC-T-06** Control panel; REST serialisation. *PLC-REQ-007, PLC-REQ-008*
- [x] **PLC-T-07** i18n (en, es). *PLC-REQ-009*
- [x] **PLC-T-08** Install/uninstall, functional and browser tests. *PLC-REQ-010, PLC-Art. 2, H-5*
- [x] **PLC-T-09** README; release `0.1.0` on PyPI by Trusted Publishing. *(Published 2026-11-28.)*

## Open questions

- **PLC-OQ-1** Whether to move the repository to the `collective` GitHub organisation after the
  first release, as the name suggests.
- **PLC-OQ-2** A Mosaic tile: only if asked for.

## Bootstrap prompt

````text
This repository will publish `collective.silverpoint`, a Plone Classic UI add-on that draws silverpoint charts through the `silverpoint` Python package. It is GPL-2.0-only. Its design is in specs/spec-pack.md, written in the silverpoint repository (~/WebstormProjects/silverpoint/changes/feature-007-bi-hosts). Read the pack, that folder's README.md and repositories/README.md §3, and the silverpoint-python pack beside it.

Do PLC-T-01 only: split the pack into specs/ without changing its content, write CLAUDE.md, generate the add-on with Cookieplone's backend add-on template and make its tests pass untouched. Show me the tree and the test output, then stop.
````

## Implementation ledger (2026-11-21)

Generated with Cookieplone's `backend_addon` template, then built test-first on **Plone 6.1.6**
(constraints from `plone/buildout.coredev` 6.1 and Zope 5.14.2) with `silverpoint` 0.10.1 from the
sibling checkout. `pytest`: 32 passed — install and clean uninstall (type, registry records, control
panel), the type, its fields and vocabularies, the spec, the control-panel defaults, validation on the
field at fault (unit and through the add form), the default view's element and fallback table, the
script tag only on pages with a chart, `@@silverpoint-chart` by UID and by spec, the script resource,
the REST serialisation, the Spanish catalog, and a Chromium test that reads the chart by keyboard on
a Classic UI page with the fallback replaced. `ruff check` and `ruff format --check` clean. Mutation
checks: skipping validation fails the form test; drawing outside the shadow root leaves the fallback
visible and fails the browser test.

### Deviations — to review

- **PLC-D1 — the role mapping and options are JSON fields**, validated against the chosen chart on
  save. Per-chart form fields would need a form that reshapes itself when the chart changes.
- **PLC-D2 — the script is served by a view** (`@@silverpoint-script.js`, from
  `silverpoint.static_path()`, immutable, versioned URL) and written by a viewlet, with its integrity,
  only on pages that hold a chart — rather than through the resource registry, which would need a
  copy of the file inside this package (PLC-DD-01).
- **PLC-D3 — `<silverpoint-chart shadow>`**: the chart is drawn in the element's shadow root, which is
  what makes it replace its light children (the fallback table).
- **PLC-D4 — `plone.volto` is not a dependency** (the template adds it): this is a Classic UI add-on.
- **PLC-D5 — tested on Plone 6.1.6 only**; 6.0 is in the classifiers but not in a local run.
  *Closed 2026-11-28:* the suite passes on 6.0.16, 6.1.6 and 6.2.3 (Python 3.12, Chromium included).

## Implementation ledger (2026-11-28) — toward PLC-T-09

`silverpoint` reached PyPI as 0.11.0 and 0.11.0.post1; 0.10.1 never was, so the pin could not install.
Test-first: `pytest` 37 passed on Plone 6.0.16, 6.1.6 and 6.2.3; `make lint` clean (ruff, pyroma
10/10, check-python-versions, zpretty).

- **H-2 — the pin is `silverpoint==0.11.0.post1`**, from PyPI; `mx.ini` no longer takes it from git.
  `tests/test_pin.py` holds the pin to the installed package; the script-tag test reads the engine's
  version instead of a typed `0.10.1`.
- **PLC-REQ-010 — the browser test runs in CI.** The shared pytest workflow has no browser, so a
  `browser` job installs Playwright's Chromium and sets `SP_REQUIRE_CHROMIUM`, under which a missing
  browser fails the keyboard test instead of skipping it (`tests/browser/chromium.py`).
- **PLC-D5 closed** — `Framework :: Plone :: 6.2` declared; a test holds the classifiers to the CI
  matrix. `requires-python` is `>=3.10,<3.14`, the Pythons CI tests.
- **PLC-T-09 prepared** — zest.releaser tags (`release = false`); the tag's workflow
  (`.github/workflows/release.yml`) builds and publishes by Trusted Publishing. The sdist no longer
  carries `.idea/` or `.vscode/`. `news/` holds the 0.1.0 fragments. Templates and profiles formatted
  by zpretty.

### Released 2026-11-28

`0.1.0` is on PyPI (https://pypi.org/project/collective.silverpoint/0.1.0/), published by Trusted
Publishing from the `0.1.0` tag (`release.yml`, environment `pypi`) with provenance attestations;
the wheel carries the compiled en/es catalogs. CI on `develop` and the PR to `main` were green (lint,
Python 3.10–3.13 × Plone 6.0/6.1/6.2, browser, coverage). `main` is back to `0.1.1.dev0`.

### Open

- PLC-OQ-1, PLC-OQ-2 unchanged.

