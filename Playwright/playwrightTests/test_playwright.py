"""
Basic Playwright API Tests
Demonstrates core Playwright features and locator strategies

Usage:
    pytest playwrightTests/test_playwright.py -v
"""

import logging
import time
from playwright.sync_api import expect, Page

logger = logging.getLogger(__name__)


def test_playwright(playwright):
    """Test basic browser launch and navigation"""
    logger.info("Starting: Basic Playwright test")
    
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    try:
        page.goto("https://playwright.com")
        logger.info("✓ Successfully navigated to Playwright.com")
    finally:
        context.close()
        browser.close()


def test_shortcut(page: Page):
    """Test using pytest-playwright shortcut for page fixture"""
    logger.info("Starting: Shortcut test")
    
    try:
        page.goto("https://google.com")
        assert page.url == "https://www.google.com/"
        logger.info("✓ Successfully used page shortcut fixture")
    except Exception as e:
        logger.error(f"✗ Test failed: {e}")
        raise


def test_coreLocators(page: Page):
    """
    Test core Playwright locator strategies
    Demonstrates: get_by_label, get_by_role, locator, check, click
    """
    logger.info("Starting: Core locators test")
    
    try:
        page.goto("https://rahulshettyacademy.com/loginpagePractise/")
        logger.info("Navigated to login page")
        
        # Fill username using label locator
        username_field = page.get_by_label("Username:")
        username_field.fill("rahulshettyacademy")
        logger.debug("Username entered")
        
        # Fill password using label locator
        password_field = page.get_by_label("Password:")
        password_field.fill("learnifdfd")
        logger.debug("Password entered")
        
        # Select dropdown by role
        dropdown = page.get_by_role("combobox")
        dropdown.select_option("teach")
        logger.debug("Dropdown selected")
        
        # Check checkbox by locator
        checkbox = page.locator("#terms")
        checkbox.check()
        logger.debug("Checkbox checked")
        
        # Click link by role
        link = page.get_by_role("link", name="terms and conditions")
        link.click()
        logger.debug("Terms link clicked")
        
        # Wait for page navigation
        page.wait_for_load_state("networkidle")
        
        # Navigate back
        page.go_back()
        
        # Click sign in button
        sign_in_button = page.get_by_role("button", name="Sign In")
        sign_in_button.click()
        logger.debug("Sign in button clicked")
        
        # Wait and verify error message
        time.sleep(2)
        error_message = page.get_by_text("Incorrect username/password.")
        expect(error_message).to_be_visible()
        
        logger.info("✓ Core locators test passed")
    except Exception as e:
        logger.error(f"✗ Test failed: {e}")
        raise


def test_firefoxBrowser(playwright):
    """Test launching and using Firefox browser"""
    logger.info("Starting: Firefox browser test")
    
    try:
        firefox_browser = playwright.firefox.launch(headless=False)
        page = firefox_browser.new_page()
        
        page.goto("https://rahulshettyacademy.com/loginpagePractise/")
        logger.info("Navigated to login page with Firefox")
        
        # Perform login steps
        page.get_by_label("Username:").fill("rahulshettyacademy")
        page.get_by_label("Password:").fill("learnifdfd")
        page.get_by_role("combobox").select_option("teach")
        page.locator("#terms").check()
        page.get_by_role("link", name="terms and conditions").click()
        
        page.wait_for_load_state("networkidle")
        page.go_back()
        
        page.get_by_role("button", name="Sign In").click()
        
        # Verify error message
        error_message = page.get_by_text("Incorrect username/password.")
        expect(error_message).to_be_visible()
        
        logger.info("✓ Firefox browser test passed")
        firefox_browser.close()
    except Exception as e:
        logger.error(f"✗ Test failed: {e}")
        raise


def test_webkitBrowser(playwright):
    """Test launching and using WebKit (Safari) browser"""
    logger.info("Starting: WebKit browser test")
    
    try:
        webkit_browser = playwright.webkit.launch(headless=False)
        page = webkit_browser.new_page()
        
        page.goto("https://playwright.com")
        title = page.title()
        
        assert "Playwright" in title, f"Unexpected title: {title}"
        
        logger.info(f"✓ WebKit browser test passed. Page title: {title}")
        webkit_browser.close()
    except Exception as e:
        logger.error(f"✗ Test failed: {e}")
        raise





