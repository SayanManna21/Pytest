"""
Login Page Object Model
Handles all login-related interactions
"""

import logging
from .dashboard import DashboardPage

logger = logging.getLogger(__name__)

# Locators
EMAIL_PLACEHOLDER = "email@example.com"
PASSWORD_PLACEHOLDER = "enter your passsword"
LOGIN_BUTTON_TEXT = "Login"


class LoginPage:
    """Page Object for Login functionality"""

    def __init__(self, page):
        """Initialize LoginPage with Playwright page object"""
        self.page = page
        self.base_url = "https://rahulshettyacademy.com/client"
        logger.info("LoginPage initialized")

    def navigate(self, url: str = None) -> None:
        """
        Navigate to login page.
        
        Args:
            url: Optional custom URL. Uses default if not provided.
        """
        target_url = url or self.base_url
        try:
            logger.info(f"Navigating to {target_url}")
            self.page.goto(target_url, wait_until="networkidle")
        except Exception as e:
            logger.error(f"Navigation failed: {e}")
            raise

    def is_login_page_loaded(self) -> bool:
        """
        Verify if login page is properly loaded.
        
        Returns:
            True if page is ready, False otherwise
        """
        try:
            email_field = self.page.get_by_placeholder(EMAIL_PLACEHOLDER)
            email_field.wait_for(timeout=10000)
            logger.info("Login page loaded successfully")
            return True
        except Exception as e:
            logger.error(f"Login page not loaded: {e}")
            return False

    def login(self, user_email: str, user_password: str) -> DashboardPage:
        """
        Perform login with provided credentials.
        
        Args:
            user_email: User email address
            user_password: User password
            
        Returns:
            DashboardPage object after successful login
            
        Raises:
            TimeoutError: If login elements not found
            Exception: If login fails
        """
        try:
            logger.info(f"Attempting login for user: {user_email}")
            
            # Fill email
            email_field = self.page.get_by_placeholder(EMAIL_PLACEHOLDER)
            email_field.wait_for(timeout=10000)
            email_field.fill(user_email)
            logger.debug("Email entered")
            
            # Fill password
            password_field = self.page.get_by_placeholder(PASSWORD_PLACEHOLDER)
            password_field.wait_for(timeout=10000)
            password_field.fill(user_password)
            logger.debug("Password entered")
            
            # Click login button
            login_button = self.page.get_by_role("button", name=LOGIN_BUTTON_TEXT)
            login_button.wait_for(timeout=10000)
            login_button.click()
            
            # Wait for navigation to dashboard
            self.page.wait_for_url("**/dashboard**", timeout=15000)
            logger.info("Login successful")
            
            return DashboardPage(self.page)
            
        except Exception as e:
            logger.error(f"Login failed for user {user_email}: {e}")
            raise

    def get_error_message(self) -> str:
        """
        Get login error message if present.
        
        Returns:
            Error message text or empty string if no error
        """
        try:
            error = self.page.locator(".error")
            if error.is_visible():
                message = error.text_content()
                logger.warning(f"Login error: {message}")
                return message
        except:
            pass
        return ""

