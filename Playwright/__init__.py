"""
Playwright Test Automation Framework

A comprehensive automation framework combining:
- Playwright for browser automation
- Pytest for test execution
- BDD for behavior-driven development
- Page Object Model design pattern
- API testing capabilities
"""

__version__ = "2.0"
__author__ = "Automation Team"

# Import commonly used fixtures and utilities
try:
    from config.helper import (
        load_json_file,
        get_credentials_from_json,
        retry_operation,
        validate_response_status,
    )
except ImportError:
    pass
