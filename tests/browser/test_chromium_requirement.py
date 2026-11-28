"""PLC-REQ-010: where CI sets SP_REQUIRE_CHROMIUM, a missing browser fails the keyboard test
instead of skipping it, so the browser test cannot pass by not running."""

import pytest
from chromium import need_chromium


def test_without_the_flag_a_missing_browser_skips(monkeypatch):
    monkeypatch.delenv("SP_REQUIRE_CHROMIUM", raising=False)
    with pytest.raises(pytest.skip.Exception, match="no Chromium"):
        need_chromium("no Chromium: not installed")


def test_with_the_flag_a_missing_browser_fails(monkeypatch):
    monkeypatch.setenv("SP_REQUIRE_CHROMIUM", "1")
    with pytest.raises(pytest.fail.Exception, match="no Chromium"):
        need_chromium("no Chromium: not installed")
