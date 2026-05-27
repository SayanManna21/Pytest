"""Allure decorators and helpers for better reporting"""

import allure
import logging
from functools import wraps
from typing import Callable, Any

logger = logging.getLogger(__name__)


def test_case(test_id: str, name: str, description: str = ""):
    """
    Decorator to add Allure test case metadata.
    
    Usage:
        @test_case("TC001", "Login Test", "Test valid login")
        def test_login(page):
            ...
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            allure.dynamic.test_id(test_id)
            allure.dynamic.title(name)
            if description:
                allure.dynamic.description(description)
            return func(*args, **kwargs)
        return wrapper
    return decorator


def severity(level: str):
    """
    Decorator to set test severity level.
    
    Levels: BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL
    
    Usage:
        @severity("CRITICAL")
        def test_critical_feature(page):
            ...
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            allure.severity(level)
            return func(*args, **kwargs)
        return wrapper
    return decorator


def feature(feature_name: str):
    """
    Decorator to assign test to a feature.
    
    Usage:
        @feature("User Authentication")
        def test_login(page):
            ...
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            allure.feature(feature_name)
            return func(*args, **kwargs)
        return wrapper
    return decorator


def story(story_name: str):
    """
    Decorator to assign test to a story.
    
    Usage:
        @story("As a user, I want to login")
        def test_login(page):
            ...
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            allure.story(story_name)
            return func(*args, **kwargs)
        return wrapper
    return decorator


def step(title: str):
    """
    Context manager for Allure steps.
    
    Usage:
        with step("Fill login form"):
            page.fill("email", "user@example.com")
    """
    return allure.step(title)


def attach_screenshot(page, name: str = "screenshot"):
    """Attach screenshot to Allure report"""
    try:
        screenshot = page.screenshot()
        allure.attach(
            screenshot,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
        logger.info(f"Screenshot attached: {name}")
    except Exception as e:
        logger.error(f"Failed to attach screenshot: {e}")


def attach_logs(log_content: str, name: str = "logs"):
    """Attach logs to Allure report"""
    try:
        allure.attach(
            log_content,
            name=name,
            attachment_type=allure.attachment_type.TEXT
        )
        logger.info(f"Logs attached: {name}")
    except Exception as e:
        logger.error(f"Failed to attach logs: {e}")


def attach_html(html_content: str, name: str = "html"):
    """Attach HTML to Allure report"""
    try:
        allure.attach(
            html_content,
            name=name,
            attachment_type=allure.attachment_type.HTML
        )
        logger.info(f"HTML attached: {name}")
    except Exception as e:
        logger.error(f"Failed to attach HTML: {e}")
