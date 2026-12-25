"""Playwright fixture: one fresh browser page per test.

It uses the Google Chrome that is already installed (channel="chrome"), on this PC and on GitHub's Ubuntu runners,
so no extra browser download is needed. Plain Playwright, not the pytest-playwright plugin: that plugin adds its own
--browser option, which the Selenium tests already use."""

import os

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def pw_browser(request):
    headed = request.config.getoption("--headed")
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=os.getenv("PW_CHANNEL", "chrome"), headless=not headed)
        yield browser
        browser.close()


@pytest.fixture
def page(pw_browser):
    context = pw_browser.new_context(viewport={"width": 1366, "height": 900})
    pg = context.new_page()
    yield pg  # a failing test gets a screenshot from the hook in the root conftest.py
    context.close()
