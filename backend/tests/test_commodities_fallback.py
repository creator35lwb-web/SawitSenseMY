"""Tests for the Commodities-API fallback.

Author: SS (Claude Code), Dec 2026
"""

import logging

import requests

from scrapers import commodities_fallback


def test_a_failed_request_never_puts_the_key_in_the_log(monkeypatch, caplog):
    key = "made-up-access-key"

    def refuse(url, params=None, **kwargs):
        # requests names the URL in its errors, and the key is in its query.
        raise requests.ConnectionError(f"Max retries exceeded with url: {url}?access_key={params['access_key']}")

    monkeypatch.setattr(commodities_fallback.requests, "get", refuse)
    with caplog.at_level(logging.WARNING, logger="scrapers.commodities_fallback"):
        assert commodities_fallback.fetch_cpo_fallback(api_key=key) is None
    assert "ConnectionError" in caplog.text
    assert key not in caplog.text
