"""
BDD Framework Tests using pytest-bdd
Implements Gherkin scenarios for order transaction flow

Feature file: features/orderTransaction.feature

Usage:
    pytest tests/test_bddFramework.py -v
    pytest tests/test_bddFramework.py -m bdd
"""

import logging
import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pathlib import Path

from pages.login import LoginPage
from utils.apiBaseFramework import APIUtils

logger = logging.getLogger(__name__)

# Load feature file
feature_file = Path(__file__).resolve().parent.parent / "features" / "orderTransaction.feature"
scenarios(str(feature_file))


@pytest.fixture
def shared_data():
    """
    Fixture to share data between BDD steps.
    Acts as a context object throughout the test scenario.
    """
    return {}


# Given Steps
@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright, username, password, shared_data):
    """
    Given: Place an order using the API with provided credentials
    
    Args:
        playwright: Playwright instance
        username: User email
        password: User password
        shared_data: Shared context dictionary
    """
    logger.info(f"Step: Placing order for user {username}")
    
    try:
        user_credentials = {
            "userEmail": username,
            "userPassword": password
        }
        api_utils = APIUtils()
        order_id = api_utils.createOrder(playwright, user_credentials)
        shared_data['order_id'] = order_id
        shared_data['user_email'] = username
        shared_data['user_password'] = password
        
        logger.info(f"Order placed successfully. Order ID: {order_id}")
    except Exception as e:
        logger.error(f"Failed to place order: {e}")
        raise


@given('the user is on landing page')
def user_on_landing_page(browserInstance, shared_data):
    """
    Given: User navigates to landing/login page
    
    Args:
        browserInstance: Browser page instance
        shared_data: Shared context dictionary
    """
    logger.info("Step: Navigating to landing page")
    
    try:
        login_page = LoginPage(browserInstance)
        login_page.navigate()
        
        assert login_page.is_login_page_loaded(), "Login page failed to load"
        shared_data['login_page'] = login_page
        
        logger.info("User is on landing page")
    except Exception as e:
        logger.error(f"Failed to load landing page: {e}")
        raise


# When Steps
@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, shared_data):
    """
    When: User logs in with provided credentials
    
    Args:
        username: User email
        password: User password
        shared_data: Shared context dictionary
    """
    logger.info(f"Step: Logging in with user {username}")
    
    try:
        login_page = shared_data['login_page']
        dashboard_page = login_page.login(username, password)
        
        assert dashboard_page.is_dashboard_loaded(), "Dashboard failed to load"
        shared_data['dashboard_page'] = dashboard_page
        
        logger.info("Login successful")
    except Exception as e:
        logger.error(f"Login failed: {e}")
        raise


@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    """
    When: User navigates to orders history page
    
    Args:
        shared_data: Shared context dictionary
    """
    logger.info("Step: Navigating to orders page")
    
    try:
        dashboard_page = shared_data['dashboard_page']
        orders_history_page = dashboard_page.selectOrdersNavLink()
        
        assert orders_history_page.is_orders_page_loaded(), "Orders page failed to load"
        shared_data['orderHistory_page'] = orders_history_page
        
        logger.info("Navigated to orders page successfully")
    except Exception as e:
        logger.error(f"Failed to navigate to orders page: {e}")
        raise


@when('select the orderId')
def select_order_id(shared_data):
    """
    When: User selects the previously created order
    
    Args:
        shared_data: Shared context dictionary
    """
    logger.info("Step: Selecting order from history")
    
    try:
        orders_history_page = shared_data['orderHistory_page']
        order_id = shared_data['order_id']
        
        logger.info(f"Selecting order: {order_id}")
        orders_details_page = orders_history_page.selectOrder(order_id)
        
        assert orders_details_page.is_order_details_page_loaded(), "Order details page failed to load"
        shared_data['orderDetails_page'] = orders_details_page
        
        logger.info("Order selected successfully")
    except Exception as e:
        logger.error(f"Failed to select order: {e}")
        raise


# Then Steps
@then('order message is successfully displayed')
def order_message_successfully_displayed(shared_data):
    """
    Then: Verify order success message is displayed
    
    Args:
        shared_data: Shared context dictionary
    """
    logger.info("Step: Verifying order success message")
    
    try:
        orders_details_page = shared_data['orderDetails_page']
        orders_details_page.verifyOrderMessage()
        
        message = orders_details_page.get_order_confirmation_text()
        logger.info(f"✓ Order message verified: {message}")
    except Exception as e:
        logger.error(f"Order message verification failed: {e}")
        raise
