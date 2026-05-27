"""
Order Details Page Object Model
Handles order confirmation and details verification
"""

import logging
from playwright.sync_api import expect

logger = logging.getLogger(__name__)

# Locators
SUCCESS_MESSAGE_LOCATOR = ".tagline"
EXPECTED_SUCCESS_MESSAGE = "Thank you for Shopping With Us"


class OrderDetailsPage:
    """Page Object for Order Details page"""

    def __init__(self, page):
        """Initialize OrderDetailsPage with Playwright page object"""
        self.page = page
        logger.info("OrderDetailsPage initialized")

    def is_order_details_page_loaded(self) -> bool:
        """
        Verify if order details page is properly loaded.
        
        Returns:
            True if success message is visible, False otherwise
        """
        try:
            message_element = self.page.locator(SUCCESS_MESSAGE_LOCATOR)
            message_element.wait_for(timeout=10000)
            logger.info("Order details page loaded successfully")
            return True
        except Exception as e:
            logger.error(f"Order details page not loaded: {e}")
            return False

    def verifyOrderMessage(self) -> bool:
        """
        Verify the order success message is displayed.
        
        Returns:
            True if success message is present and correct
            
        Raises:
            AssertionError: If expected message not found
        """
        try:
            logger.info("Verifying order success message")
            message_element = self.page.locator(SUCCESS_MESSAGE_LOCATOR)
            
            # Use Playwright's expect API for assertion
            expect(message_element).to_contain_text(EXPECTED_SUCCESS_MESSAGE)
            
            message_text = message_element.text_content()
            logger.info(f"Order message verified: {message_text}")
            return True
        except Exception as e:
            logger.error(f"Order message verification failed: {e}")
            raise

    def get_order_confirmation_text(self) -> str:
        """
        Get the full order confirmation message text.
        
        Returns:
            The confirmation message text
        """
        try:
            message_element = self.page.locator(SUCCESS_MESSAGE_LOCATOR)
            message_element.wait_for(timeout=10000)
            text = message_element.text_content()
            logger.info(f"Retrieved confirmation text: {text}")
            return text
        except Exception as e:
            logger.error(f"Failed to get confirmation text: {e}")
            return ""

    def get_order_id_from_details(self) -> str:
        """
        Extract order ID from order details page if visible.
        
        Returns:
            Order ID or empty string if not found
        """
        try:
            # Adjust selector based on actual HTML structure
            order_id_element = self.page.locator("[type='text'][disabled]").first
            if order_id_element.is_visible():
                order_id = order_id_element.input_value()
                logger.info(f"Retrieved order ID from details: {order_id}")
                return order_id
        except Exception as e:
            logger.debug(f"Could not retrieve order ID from details: {e}")
        return ""
