# Changelog

<!--
   You should *NOT* be adding new change log entries to this file.
   You should create a file in the news directory instead.
   For helpful instructions, please see:
   https://github.com/plone/plone.releaser/blob/master/ADD-A-NEWS-ITEM.rst
-->

<!-- towncrier release notes start -->

## 0.1.0 (2026-11-28)


### Feature

- The *Chart* type: silverpoint charts as Plone content, validated on save with the `silverpoint` package, a Classic UI view with the data table as its fallback, `@@silverpoint-chart` for templates, control-panel defaults, the spec in `plone.restapi`, English and Spanish. @ecrespo 


### Bugfix

- Ship the compiled en/es catalogs in the distributions built by the release workflow. @ecrespo 


### Internal

- Draw with `silverpoint` 0.11.0.post1 from PyPI (was 0.10.1 from git); declare and test Plone 6.0, 6.1 and 6.2; CI runs the keyboard test in Chromium and fails when no browser is there; tags publish to PyPI by Trusted Publishing. @ecrespo
