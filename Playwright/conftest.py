import pytest
import logging
from typing import Generator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    """Add custom command-line options for pytest"""
    parser.addoption(
        "--browser_name", 
        action="store", 
        default="chrome", 
        help="browser selection: chrome, firefox, webkit"
    )
    parser.addoption(
        "--url_name", 
        action="store", 
        default="https://rahulshettyacademy.com/client", 
        help="base URL for the application"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        help="run tests in headless mode"
    )
    parser.addoption(
        "--slow_motion",
        action="store",
        default="0",
        help="add delay between actions (milliseconds)"
    )


@pytest.fixture(scope="session")
def user_credentials(request):
    """Session-scoped fixture for user credentials"""
    return request.param


@pytest.fixture
def browserInstance(playwright, request) -> Generator:
    """
    Fixture to provide a Playwright page instance for tests.
    Handles browser launch, context creation, and cleanup.
    """
    browser_name = request.config.getoption("browser_name").lower()
    url_name = request.config.getoption("url_name")
    headless = request.config.getoption("headless")
    slow_motion = int(request.config.getoption("slow_motion"))

    logger.info(f"Launching {browser_name} browser (headless={headless})")

    # Launch browser based on selection
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=headless, slow_mo=slow_motion)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=headless, slow_mo=slow_motion)
    elif browser_name == "webkit":
        browser = playwright.webkit.launch(headless=headless, slow_mo=slow_motion)
    else:
        raise ValueError(f"Browser '{browser_name}' not supported. Use chrome, firefox, or webkit.")

    # Create context and page with logging
    context = browser.new_context()
    page = context.new_page()
    logger.info(f"Browser instance created. Base URL: {url_name}")

    yield page

    # Cleanup
    logger.info("Closing browser instance")
    context.close()
    browser.close()