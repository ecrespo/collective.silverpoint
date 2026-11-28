# collective.silverpoint — context for agents

Read [`specs/constitution.md`](specs/constitution.md) before proposing or writing code. It inherits
H-1..H-8 from silverpoint (`changes/feature-007-bi-hosts/repositories/README.md` §3: one engine, a
pinned line, generated manifests, conformance, nothing lost on the way in, the host's rules, specs as
the source, shown not inferred) and adds:

- **PLC-Art. 1 — A chart is content.** Its table, role mapping, options and appearance are fields with workflow, permissions, versioning and search, like any other content.
- **PLC-Art. 2 — Installs and uninstalls cleanly.** GenericSetup profiles for both; uninstalling leaves no registry record, resource or type behind.
- **PLC-Art. 3 — Licence boundary.** GPL-2.0 code lives here only. Nothing is copied from this repository into an MIT one.

Draws with: PyPI `silverpoint` (MIT), which vendors the standalone file.

Stack: Cookieplone's backend add-on template; Plone 6.0 and 6.1+ (Classic UI); Python as those support; `plone.app.testing`; `pytest`.

Specs: `specs/prd.md` (PLC-REQ-001..PLC-REQ-010), `specs/technical-design.md`, `specs/tasks.md`.
`specs/spec-pack.md` is the pack as written in silverpoint's `changes/feature-007-bi-hosts/repositories/`;
the four files are its split, unchanged.

## Status

Implemented 2026-11-21: PLC-T-01..-08. 2026-11-28: the pin moved to `silverpoint==0.11.0.post1`
from PyPI, the suite passes on Plone 6.0.16, 6.1.6 and 6.2.3 (37 tests, Chromium included; PLC-D5
closed), CI runs the keyboard test with `SP_REQUIRE_CHROMIUM`, and the Trusted Publishing workflow is in
place. **0.1.0 released on PyPI 2026-11-28** (PLC-T-09 done). Ledger and deviations (PLC-D1..D5) in
`specs/tasks.md`.

Releasing: from `main`, `.venv/bin/fullrelease` (or `make release`) with the `release` extras
installed. It runs check-manifest, pyroma and `towncrier check` (against `origin/main`), writes the
changelog from `news/`, tags and pushes; the tag's `release.yml` builds (compiling the `.mo`) and
publishes. Branches: work on `develop`, PR to `main`.

Commands (need `uv`): `make install` (Plone `PLONE_VERSION`, default 6.2.3, via mxdev), `make test`
(or `.venv/bin/pytest tests`), `make lint` (ruff, pyroma, check-python-versions, zpretty — all must
pass), `make format`, `make i18n`, `make start`. Another Plone: `make clean && make install
PLONE_VERSION=6.1.6`. The keyboard test needs `playwright` and its Chromium in the venv (`uv pip install
playwright && .venv/bin/playwright install chromium`) or `SP_CHROMIUM`; it skips without one unless
`SP_REQUIRE_CHROMIUM=1`.

Layout: `src/collective/silverpoint/` — `content/chart.py` (schema, `build`, `spec_of`,
`validate_chart`), `table.py` (CSV/JSON to rows), `browser/` (views, forms, viewlet, `chart.pt`),
`controlpanels/`, `serializers/`, `vocabularies/` (from `silverpoint.catalog`), `profiles/`
(default, uninstall), `locales/` (en, es). Tests mirror it under `tests/`; `tests/test_pin.py` holds
the pin and the classifiers to what runs.

- GPL-2.0 code lives here only (PLC-Art. 3); the spec, validation and script come from `silverpoint`.
- To move the pin: change `pyproject.toml`; `tests/test_pin.py` and the script-tag test follow the
  installed package. Changes need a `news/` fragment (towncrier).

## Working rules

- Test-first; every task and test cites the PLC-REQ it implements or verifies (H-7, H-8).
- Every list of charts, roles, options and appearance values is generated from the pinned
  `host-catalog.json`, with a `--check` CI runs (H-3). Nothing in those lists is typed by hand.
- The engine is one pinned version of one silverpoint line, verified against `integrity.json` (H-2);
  the hosts kit is the zip attached to each silverpoint GitHub release.
- Specs and code are written in English.
