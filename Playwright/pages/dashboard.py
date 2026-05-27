"""
Dashboard Page Object Model
Handles dashboard navigation and interactions
"""

import logging
from .ordersHistory import OrdersHistoryPage

logger = logging.getLogger(__name__)

# Locators
ORDERS_BUTTON_TEXT = "ORDERS"
LOGOUT_BUTTON_TEXT = "SIGN OUT"


class DashboardPage:
    """Page Object for Dashboard functionality"""

    def __init__(self, page):
        """Initialize DashboardPage with Playwright page object"""
        self.page = page
        logger.info("DashboardPage initialized")

    def is_dashboard_loaded(self) -> bool:
        """
        Verify if dashboard page is properly loaded.
        
        Returns:
            True if dashboard is loaded, False otherwise
        """
        try:
            orders_button = self.page.get_by_role("button", name=ORDERS_BUTTON_TEXT)
            orders_button.wait_for(timeout=10000)
            logger.info("Dashboard loaded successfully")
            return True
        except Exception as e:
            logger.error(f"Dashboard not loaded: {e}")
            return False

    def selectOrdersNavLink(self) -> OrdersHistoryPage:
        """
        Click on Orders navigation button and navigate to orders history page.
        
        Returns:
            OrdersHistoryPage object
            
        Raises:
            Exception: If Orders button not found or click fails
        """
        try:
            logger.info("Attempting to navigate to Orders page")
            orders_button = self.page.get_by_role("button", name=ORDERS_BUTTON_TEXT)
            orders_button.wait_for(timeout=10000)
            orders_button.click()
            
            # Wait for orders page to load
            self.page.wait_for_url("**/orders**", timeout=15000)
            logger.info("Navigated to Orders page successfully")
            
            return OrdersHistoryPage(self.page)
        except Exception as e:
            logger.error(f"Failed to navigate to Orders: {e}")
            raise

    def logout(self) -> None:
        """
        Logout from dashboard.
        
        Raises:
            Exception: If logout fails
        """
        try:
            logger.info("Attempting logout")
            logout_button = self.page.get_by_role("button", name=LOGOUT_BUTTON_TEXT)
            logout_button.wait_for(timeout=10000)
            logout_button.click()
            
            # Wait for redirect to login page
            self.page.wait_for_url("**/login**", timeout=15000)
            logger.info("Logout successful")
        except Exception as e:
            logger.error(f"Logout failed: {e}")
            raise
