"""PLC-REQ-010: the browser test skips where no Chromium is installed (a developer's
machine) and fails where CI requires one (SP_REQUIRE_CHROMIUM)."""

import os

import pytest


def need_chromium(reason: str):
    if os.environ.get("SP_REQUIRE_CHROMIUM"):
        pytest.fail(reason)
    pytest.skip(reason)
