"""Shared PyTest fixtures: the browser (one fresh browser per test) and a screenshot when a UI test fails."""

import os
from pathlib import Path

import pytest

ROOT = Path(__file__).parent
# Selenium Manager downloads the matching chromedriver; keep it inside the project, not in the user profile.
os.environ.setdefault("SE_CACHE_PATH", str(ROOT / ".cache" / "selenium"))

from selenium import webdriver  # (must come after SE_CACHE_PATH is set)


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="show the browser window (default: headless)")
    parser.addoption("--browser", choices=("chrome", "firefox"), default="chrome", help="browser for the UI tests")


def _firefox(headed: bool):
    options = webdriver.FirefoxOptions()
    if not headed:
        options.add_argument("-headless")
    drv = webdriver.Firefox(options=options)
    drv.set_window_size(1366, 900)
    return drv


def _chrome(headed: bool):
    options = webdriver.ChromeOptions()
    if not headed:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    # Chrome's "change your password" warning pops up for the public demo password and blocks clicks.
    options.add_experimental_option("prefs", {"credentials_enable_service": False,
                                              "profile.password_manager_enabled": False,
                                              "profile.password_manager_leak_detection": False})
    options.add_argument("--disable-features=PasswordLeakDetection")
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver(request):
    start = {"chrome": _chrome, "firefox": _firefox}[request.config.getoption("--browser")]
    drv = start(request.config.getoption("--headed"))
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """When a UI test (Selenium or Playwright) fails, save a screenshot to reports/screenshots and attach it to the HTML report."""
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page")  # the Playwright tests (tests/playwright)
    if report.when == "call" and report.failed and page is not None:
        folder = ROOT / "reports" / "screenshots"
        folder.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(folder / f"{item.name}.png"))
    drv = item.funcargs.get("driver")
    if report.when == "call" and report.failed and drv is not None:
        folder = ROOT / "reports" / "screenshots"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{item.name}.png"
        drv.save_screenshot(str(path))
        extras = getattr(report, "extras", [])
        try:
            from pytest_html import extras as html_extras
            extras.append(html_extras.png(drv.get_screenshot_as_base64()))
        except ImportError:
            pass
        report.extras = extras
