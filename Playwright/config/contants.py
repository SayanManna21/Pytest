"""
Application constants and configuration values
"""

import os
from typing import Final

# Base URLs
BASE_URL: Final[str] = os.getenv("BASE_URL", "https://rahulshettyacademy.com")
CLIENT_URL: Final[str] = f"{BASE_URL}/client"

# API Endpoints
API_BASE_URL: Final[str] = BASE_URL
AUTH_ENDPOINT: Final[str] = "/api/ecom/auth/login"
CREATE_ORDER_ENDPOINT: Final[str] = "/api/ecom/order/create-order"
GET_ORDERS_ENDPOINT: Final[str] = "/api/ecom/order/get-orders"

# Default test data
DEFAULT_COUNTRY: Final[str] = "India"
DEFAULT_PRODUCT_ID: Final[str] = "6960eae1c941646b7a8b3ed3"

# Timeouts (in milliseconds)
DEFAULT_TIMEOUT: Final[int] = 30000  # 30 seconds
NAVIGATION_TIMEOUT: Final[int] = 30000
WAIT_TIMEOUT: Final[int] = 10000

# Test messages
SUCCESS_MESSAGE: Final[str] = "Thank you for Shopping With Us"
ERROR_MESSAGE_INVALID_CREDENTIALS: Final[str] = "Incorrect username/password."

# Locators - Message validation
ORDER_SUCCESS_LOCATOR: Final[str] = ".tagline"
ORDERS_BUTTON_LOCATOR: Final[str] = "button[role='button']"
LOGIN_BUTTON_LOCATOR: Final[str] = "button[name='Login']"

# Headers
CONTENT_TYPE_JSON: Final[str] = "application/json"
AUTHORIZATION_HEADER: Final[str] = "Authorization"

# Logging
LOG_LEVEL: Final[str] = os.getenv("LOG_LEVEL", "INFO")
