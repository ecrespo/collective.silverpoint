# collective.silverpoint

[silverpoint](https://github.com/ecrespo/silverpoint) charts as Plone content: a **Chart** type with
a Classic UI view, a browser view to embed a chart in any template, and the chart's script loaded
only on pages that hold one. Licence: GPL-2.0-only.

Draws with **silverpoint 0.11** — the [`silverpoint`](https://pypi.org/project/silverpoint/) Python
package 0.11.0.post1 (MIT), pinned in `pyproject.toml`, which carries the library's own script and its
integrity hash. Works with Plone 6.0, 6.1 and 6.2 (Classic UI) on Python 3.10–3.13.

## Installation

Add `collective.silverpoint` to your Plone's requirements (or buildout eggs), restart, and activate
**collective.silverpoint** under *Site Setup → Add-ons*. The package registers itself through
`z3c.autoinclude`; its install profile also installs `plone.restapi`. Uninstalling removes the type,
the control panel and every registry record it added.

## The Chart type

- **Chart**: any of the 56 charts a table can feed, grouped by family.
- **Data**: a CSV or JSON *Table file*, or the *Table as text*; the *Role mapping* as JSON
  (`{"x": "team", "value": "wins"}`).
- **Display**: the chart's *Options* as JSON (`{"orientation": "rows"}`), ground, substrate, mode,
  palette and the data table.

A chart is content: it has workflow, permissions, versioning and search like any other item.

The add and edit forms validate the chart with the `silverpoint` package and show its message on the
field at fault — "the data has no column "draws"" on the role mapping, an unknown option on the
options.

The view writes a `<silverpoint-chart shadow>` element with the spec in a JSON child and, inside it,
the title, the description and the data as an HTML table: what a reader without script and a search
engine get. The chart is drawn in the element's shadow root and replaces it when the script runs. The
markup has no inline script, so it works under Plone's default Content-Security-Policy.

The script is served by the site itself at `@@silverpoint-script.js?v=<version>` (immutable, with its
`integrity` hash) and its tag is written only on pages that hold a chart.

The control panel (*Silverpoint charts*) holds the ground, substrate, mode and palette a chart takes
when it sets none. `plone.restapi` serialises a Chart with its spec under `silverpoint_spec`, which
`volto-silverpoint` can draw.

## Embedding a chart

```xml
<div tal:replace="structure python: context.restrictedTraverse('@@silverpoint-chart')(uid=chart_uid)" />
<div tal:replace="structure python: context.restrictedTraverse('@@silverpoint-chart')(spec={'chart': 'bar-chart', 'data': rows, 'props': {'xKey': 'team', 'valueKey': 'wins'}})" />
```

An unknown UID renders nothing.

## Development

Requires [uv](https://docs.astral.sh/uv/).

```sh
make install     # Plone (PLONE_VERSION, default 6.2.3) with this add-on, and the instance config
make test        # pytest: install/uninstall, the type, validation, views, REST, i18n, the pin, a Chromium keyboard test
make lint        # ruff, pyroma, check-python-versions, zpretty
make format      # apply ruff and zpretty
make i18n        # update the .pot and the en/es catalogs
make start       # http://localhost:8080 (admin / admin)
make create-site # a fresh site with the add-on
```

Other Plone versions: `make clean && make install PLONE_VERSION=6.1.6`.

The keyboard test drives Playwright's Chromium: `uv pip install playwright && .venv/bin/playwright
install chromium`, or point `SP_CHROMIUM=/path/to/chrome` at a browser. Without one the test is
skipped; with `SP_REQUIRE_CHROMIUM=1` (as in CI) it fails instead.

CI (`.github/workflows/main.yml`) runs lint, the suite on Python 3.10–3.13 × Plone 6.0, 6.1 and 6.2,
coverage, and the keyboard test in Chromium.

Changes go in `news/` as [towncrier](https://towncrier.readthedocs.io/) fragments
(`news/<issue>.<type>`, types: breaking, feature, bugfix, internal, documentation, tests).

## Releasing

`make release` runs zest.releaser, which updates the changelog and tags the version without uploading
(`release = false`). The tag triggers `.github/workflows/release.yml`, which builds the sdist and the
wheel and publishes them to PyPI by Trusted Publishing (environment `pypi`).

## Licence

GPL-2.0-only (see `LICENSE.GPL`). The `silverpoint` package it draws with is MIT; nothing from this
repository is copied into an MIT one.
