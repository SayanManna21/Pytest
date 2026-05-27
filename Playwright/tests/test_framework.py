"""
End-to-End Framework Tests
Tests combining API order creation with UI verification

Usage:
    pytest tests/test_framework.py --browser_name chrome -m smoke
    pytest tests/test_framework.py --browser_name firefox --headless
"""

import json
import logging
from pathlib import Path
import pytest
from playwright.sync_api import Playwright, expect

from pages.login import LoginPage
from pages.dashboard import DashboardPage
from utils.apiBaseFramework import APIUtils
from config.helper import get_credentials_from_json

logger = logging.getLogger(__name__)

# Load test data from JSON file
CREDENTIALS_FILE = 'Playwright/data/credentials.json'

try:
    user_credentials_list = get_credentials_from_json(CREDENTIALS_FILE)
    logger.info(f"Loaded {len(user_credentials_list)} test user(s)")
except Exception as e:
    logger.error(f"Failed to load credentials: {e}")
    user_credentials_list = []


@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    """
    End-to-end test: Create order via API, verify via UI
    
    Flow:
    1. Create order using API
    2. Login to application
    3. Navigate to orders page
    4. Find and select created order
    5. Verify order success message
    
    Args:
        playwright: Playwright instance (pytest fixture)
        browserInstance: Browser page instance (custom fixture)
        user_credentials: User credentials (parametrized)
    """
    username = user_credentials.get("userEmail")
    password = user_credentials.get("userPassword")
    
    logger.info(f"Starting E2E test for user: {username}")
    
    try:
        # Step 1: Create order via API
        logger.info("Step 1: Creating order via API")
        api_utils = APIUtils()
        order_id = api_utils.createOrder(playwright, user_credentials)
        logger.info(f"Order created with ID: {order_id}")
        
        # Step 2: Login to application
        logger.info("Step 2: Logging into application")
        login_page = LoginPage(browserInstance)
        login_page.navigate()
        assert login_page.is_login_page_loaded(), "Login page failed to load"
        
        dashboard_page = login_page.login(username, password)
        assert dashboard_page.is_dashboard_loaded(), "Dashboard failed to load"
        logger.info("Login successful")
        
        # Step 3: Navigate to orders page
        logger.info("Step 3: Navigating to orders page")
        orders_history_page = dashboard_page.selectOrdersNavLink()
        assert orders_history_page.is_orders_page_loaded(), "Orders page failed to load"
        logger.info("Orders page loaded")
        
        # Step 4: Select the created order
        logger.info(f"Step 4: Selecting order {order_id}")
        orders_details_page = orders_history_page.selectOrder(order_id)
        assert orders_details_page.is_order_details_page_loaded(), "Order details page failed to load"
        logger.info("Order details page loaded")
        
        # Step 5: Verify order success message
        logger.info("Step 5: Verifying order success message")
        orders_details_page.verifyOrderMessage()
        logger.info("Order verification successful")
        
        logger.info(f"✓ E2E test passed for user: {username}")
        
    except Exception as e:
        logger.error(f"✗ E2E test failed: {e}")
        raise


@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_multiple_orders_creation(playwright: Playwright, user_credentials):
    """
    Test creating multiple orders for the same user.
    
    Args:
        playwright: Playwright instance
        user_credentials: User credentials for API calls
    """
    username = user_credentials.get("userEmail")
    logger.info(f"Starting multiple orders test for user: {username}")
    
    try:
        api_utils = APIUtils()
        orders = []
        
        # Create 2 orders
        for i in range(2):
            logger.info(f"Creating order {i+1}/2")
            order_id = api_utils.createOrder(playwright, user_credentials)
            orders.append(order_id)
            logger.info(f"Order {i+1} created: {order_id}")
        
        assert len(orders) == 2, "Failed to create 2 orders"
        assert orders[0] != orders[1], "Orders have same ID"
        
        logger.info(f"✓ Multiple orders test passed. Orders: {orders}")
        
    except Exception as e:
        logger.error(f"✗ Multiple orders test failed: {e}")
        raise
