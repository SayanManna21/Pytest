"""
API Utilities for E-Commerce Platform
Handles authentication and order creation via REST API
"""

import logging
from typing import Dict, Any, Optional
from playwright.sync_api import Playwright

logger = logging.getLogger(__name__)

# API Configuration
API_BASE_URL = "https://rahulshettyacademy.com"
AUTH_ENDPOINT = "/api/ecom/auth/login"
CREATE_ORDER_ENDPOINT = "/api/ecom/order/create-order"
GET_ORDERS_ENDPOINT = "/api/ecom/order/get-orders"

# Default order payload
DEFAULT_COUNTRY = "India"
DEFAULT_PRODUCT_ID = "6960eae1c941646b7a8b3ed3"


class APIUtils:
    """Utility class for API operations"""

    def __init__(self):
        """Initialize APIUtils"""
        self.api_base_url = API_BASE_URL
        logger.info("APIUtils initialized")

    def getToken(self, playwright: Playwright, user_credentials: Dict[str, str]) -> Optional[str]:
        """
        Authenticate user and retrieve JWT token.
        
        Args:
            playwright: Playwright instance
            user_credentials: Dictionary with 'userEmail' and 'userPassword'
            
        Returns:
            JWT token string
            
        Raises:
            AssertionError: If authentication fails
            KeyError: If token not in response
        """
        try:
            user_email = user_credentials.get('userEmail')
            user_password = user_credentials.get('userPassword')
            
            if not user_email or not user_password:
                raise ValueError("userEmail and userPassword are required")
            
            logger.info(f"Authenticating user: {user_email}")
            
            api_request_context = playwright.request.new_context(base_url=self.api_base_url)
            
            auth_payload = {
                "userEmail": user_email,
                "userPassword": user_password
            }
            
            response = api_request_context.post(
                AUTH_ENDPOINT,
                data=auth_payload
            )
            
            # Validate response
            assert response.ok, f"Authentication failed with status {response.status}: {response.text()}"
            logger.debug(f"Auth response: {response.json()}")
            
            response_body = response.json()
            token = response_body.get('token')
            
            if not token:
                raise KeyError("Token not found in authentication response")
            
            logger.info("Token retrieved successfully")
            api_request_context.dispose()
            return token
            
        except Exception as e:
            logger.error(f"Failed to retrieve token: {e}")
            raise

    def createOrder(self, playwright: Playwright, user_credentials: Dict[str, str], 
                   country: str = DEFAULT_COUNTRY, product_id: str = DEFAULT_PRODUCT_ID) -> Optional[str]:
        """
        Create an order via API.
        
        Args:
            playwright: Playwright instance
            user_credentials: Dictionary with 'userEmail' and 'userPassword'
            country: Country for the order (default: India)
            product_id: Product ID to order (default: DEFAULT_PRODUCT_ID)
            
        Returns:
            Order ID
            
        Raises:
            AssertionError: If order creation fails
            KeyError: If order ID not in response
        """
        try:
            logger.info("Creating order...")
            
            # Get authentication token
            token = self.getToken(playwright, user_credentials)
            
            # Prepare order payload
            orders_payload = {
                "orders": [
                    {
                        "country": country,
                        "productOrderedId": product_id
                    }
                ]
            }
            
            api_request_context = playwright.request.new_context(base_url=self.api_base_url)
            
            headers = {
                "Authorization": token,
                "Content-Type": "application/json"
            }
            
            response = api_request_context.post(
                CREATE_ORDER_ENDPOINT,
                data=orders_payload,
                headers=headers
            )
            
            # Validate response
            assert response.ok, f"Order creation failed with status {response.status}: {response.text()}"
            logger.debug(f"Order creation response: {response.json()}")
            
            response_body = response.json()
            order_id = response_body.get('orders', [None])[0]
            
            if not order_id:
                raise KeyError("Order ID not found in response")
            
            logger.info(f"Order created successfully. Order ID: {order_id}")
            api_request_context.dispose()
            return order_id
            
        except Exception as e:
            logger.error(f"Failed to create order: {e}")
            raise

    def getOrders(self, playwright: Playwright, user_credentials: Dict[str, str]) -> Optional[list]:
        """
        Retrieve user's orders.
        
        Args:
            playwright: Playwright instance
            user_credentials: Dictionary with 'userEmail' and 'userPassword'
            
        Returns:
            List of orders
            
        Raises:
            Exception: If API call fails
        """
        try:
            logger.info("Retrieving orders...")
            
            token = self.getToken(playwright, user_credentials)
            api_request_context = playwright.request.new_context(base_url=self.api_base_url)
            
            headers = {
                "Authorization": token,
                "Content-Type": "application/json"
            }
            
            response = api_request_context.get(
                GET_ORDERS_ENDPOINT,
                headers=headers
            )
            
            assert response.ok, f"Failed to retrieve orders: {response.status}"
            logger.debug(f"Orders response: {response.json()}")
            
            response_body = response.json()
            orders = response_body.get('orders', [])
            
            logger.info(f"Retrieved {len(orders)} orders")
            api_request_context.dispose()
            return orders
            
        except Exception as e:
            logger.error(f"Failed to retrieve orders: {e}")
            raise

