"""
Root conftest for entire test framework
Provides shared fixtures and configuration
"""

import pytest
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "Playwright"))


@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """Setup test environment before running tests"""
    # Load environment variables if .env file exists
    try:
        from dotenv import load_dotenv
        env_file = Path(__file__).parent / ".env"
        if env_file.exists():
            load_dotenv(env_file)
    except ImportError:
        pass
    
    yield
    # Cleanup after all tests


@pytest.fixture
def test_data_dir():
    """Fixture to get test data directory"""
    return Path(__file__).parent / "Playwright" / "data"


@pytest.fixture
def features_dir():
    """Fixture to get features directory"""
    return Path(__file__).parent / "Playwright" / "features"
