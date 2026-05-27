"""
Helper utility functions for the automation framework
"""

import logging
import json
from pathlib import Path
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


def load_json_file(file_path: str) -> Dict[str, Any]:
    """
    Load and parse a JSON file.
    
    Args:
        file_path: Absolute or relative path to JSON file
        
    Returns:
        Parsed JSON as dictionary
        
    Raises:
        FileNotFoundError: If file doesn't exist
        json.JSONDecodeError: If JSON is invalid
    """
    try:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        logger.info(f"Successfully loaded JSON from: {file_path}")
        return data
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON in file {file_path}: {e}")
        raise
    except Exception as e:
        logger.error(f"Error loading file {file_path}: {e}")
        raise


def get_credentials_from_json(credentials_file: str) -> list:
    """
    Extract user credentials from JSON file.
    
    Args:
        credentials_file: Path to credentials JSON file
        
    Returns:
        List of credential dictionaries
    """
    data = load_json_file(credentials_file)
    credentials = data.get('user_credentials', [])
    logger.info(f"Loaded {len(credentials)} user credential(s)")
    return credentials


def retry_operation(func, max_attempts: int = 3, delay: float = 1.0, *args, **kwargs):
    """
    Retry a function with exponential backoff.
    
    Args:
        func: Function to retry
        max_attempts: Maximum number of attempts
        delay: Initial delay in seconds
        *args: Positional arguments for func
        **kwargs: Keyword arguments for func
        
    Returns:
        Function result
        
    Raises:
        Exception: If all attempts fail
    """
    import time
    
    for attempt in range(1, max_attempts + 1):
        try:
            logger.info(f"Attempt {attempt}/{max_attempts}")
            return func(*args, **kwargs)
        except Exception as e:
            if attempt == max_attempts:
                logger.error(f"All {max_attempts} attempts failed")
                raise
            wait_time = delay * (2 ** (attempt - 1))
            logger.warning(f"Attempt {attempt} failed: {e}. Retrying in {wait_time}s...")
            time.sleep(wait_time)


def wait_and_execute(page, selector: str, action: str, *args, timeout: int = 10000) -> None:
    """
    Wait for an element and execute an action on it.
    
    Args:
        page: Playwright page object
        selector: Element selector
        action: Action to perform (click, fill, check, etc.)
        *args: Arguments for the action
        timeout: Wait timeout in milliseconds
    """
    try:
        element = page.locator(selector)
        element.wait_for(timeout=timeout)
        getattr(element, action)(*args)
        logger.info(f"Successfully executed '{action}' on '{selector}'")
    except Exception as e:
        logger.error(f"Failed to execute '{action}' on '{selector}': {e}")
        raise


def extract_token_from_response(response_json: Dict[str, Any]) -> Optional[str]:
    """
    Extract authentication token from API response.
    
    Args:
        response_json: API response as dictionary
        
    Returns:
        Token string or None if not found
    """
    token = response_json.get('token')
    if token:
        logger.info("Token extracted successfully")
    else:
        logger.warning("Token not found in response")
    return token


def extract_order_id_from_response(response_json: Dict[str, Any]) -> Optional[str]:
    """
    Extract order ID from API response.
    
    Args:
        response_json: API response as dictionary
        
    Returns:
        Order ID or None if not found
    """
    try:
        order_id = response_json.get('orders', [None])[0]
        if order_id:
            logger.info(f"Order ID extracted: {order_id}")
        return order_id
    except (KeyError, IndexError) as e:
        logger.error(f"Failed to extract order ID: {e}")
        return None


def validate_response_status(response, expected_status: int = 200) -> bool:
    """
    Validate API response status code.
    
    Args:
        response: API response object
        expected_status: Expected status code
        
    Returns:
        True if status matches, False otherwise
    """
    if response.status == expected_status:
        logger.info(f"Response status {response.status} is valid")
        return True
    else:
        logger.error(f"Expected status {expected_status}, got {response.status}")
        return False
