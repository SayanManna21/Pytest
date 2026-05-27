"""
Orders History Page Object Model
Handles orders list and selection
"""

import logging
from .orderDetails import OrderDetailsPage

logger = logging.getLogger(__name__)

# Locators
VIEW_BUTTON_TEXT = "View"


class OrdersHistoryPage:
    """Page Object for Orders History page"""

    def __init__(self, page):
        """Initialize OrdersHistoryPage with Playwright page object"""
        self.page = page
        logger.info("OrdersHistoryPage initialized")

    def is_orders_page_loaded(self) -> bool:
        """
        Verify if orders page is properly loaded.
        
        Returns:
            True if orders table is visible, False otherwise
        """
        try:
            table = self.page.locator("table")
            table.wait_for(timeout=10000)
            logger.info("Orders page loaded successfully")
            return True
        except Exception as e:
            logger.error(f"Orders page not loaded: {e}")
            return False

    def selectOrder(self, order_id: str) -> OrderDetailsPage:
        """
        Find and select an order by its ID.
        
        Args:
            order_id: The order ID to search for
            
        Returns:
            OrderDetailsPage object
            
        Raises:
            TimeoutError: If order not found
            Exception: If selection fails
        """
        try:
            logger.info(f"Searching for order ID: {order_id}")
            
            # Find the row containing the order ID
            row = self.page.locator("tr").filter(has_text=order_id)
            row.wait_for(timeout=10000)
            logger.debug(f"Order row found for ID: {order_id}")
            
            # Click the View button in that row
            view_button = row.get_by_role("button", name=VIEW_BUTTON_TEXT)
            view_button.wait_for(timeout=10000)
            view_button.click()
            
            # Wait for order details page to load
            self.page.wait_for_url("**/order-details/**", timeout=15000)
            logger.info(f"Order {order_id} selected successfully")
            
            return OrderDetailsPage(self.page)
        except Exception as e:
            logger.error(f"Failed to select order {order_id}: {e}")
            raise

    def get_order_count(self) -> int:
        """
        Get the number of orders displayed on the page.
        
        Returns:
            Number of orders in the history
        """
        try:
            rows = self.page.locator("tr")
            count = rows.count() - 1  # Subtract header row
            logger.info(f"Found {count} orders")
            return count
        except Exception as e:
            logger.error(f"Failed to get order count: {e}")
            return 0

    def get_all_order_ids(self) -> list:
        """
        Get all order IDs from the current page.
        
        Returns:
            List of order IDs
        """
        try:
            rows = self.page.locator("tr")
            order_ids = []
            
            for i in range(1, rows.count()):  # Skip header row
                row = rows.nth(i)
                # Get the first column which typically contains the order ID
                cells = row.locator("td")
                if cells.count() > 0:
                    order_id = cells.first.text_content().strip()
                    order_ids.append(order_id)
            
            logger.info(f"Retrieved {len(order_ids)} order IDs")
            return order_ids
        except Exception as e:
            logger.error(f"Failed to get order IDs: {e}")
            return []
