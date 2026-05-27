# Playwright-Pytest Automation Framework

A comprehensive test automation framework combining Playwright for browser automation, Pytest for test execution, and BDD for behavior-driven development.

## 📋 Project Structure

```
Playwright_Python/PytestStart/
├── Playwright/
│   ├── config/
│   │   ├── contants.py          # Application constants
│   │   └── helper.py             # Utility helper functions
│   ├── data/
│   │   └── credentials.json      # Test user credentials
│   ├── features/
│   │   └── orderTransaction.feature  # BDD feature files
│   ├── pages/
│   │   ├── login.py              # Login page object
│   │   ├── dashboard.py          # Dashboard page object
│   │   ├── ordersHistory.py      # Orders history page object
│   │   └── orderDetails.py       # Order details page object
│   ├── playwrightTests/
│   │   └── test_playwright.py    # Basic Playwright tests
│   ├── tests/
│   │   ├── test_framework.py     # E2E framework tests
│   │   └── test_bddFramework.py  # BDD tests
│   ├── utils/
│   │   ├── apiBase.py            # API utilities (legacy)
│   │   └── apiBaseFramework.py   # Enhanced API utilities
│   └── conftest.py               # Pytest configuration & fixtures
├── requirements.txt              # Python dependencies
├── pytest.ini                    # Pytest configuration
└── README.md                     # This file
```

## 🏗️ Architecture

### Page Object Model (POM)
- Encapsulates all UI interactions for each page
- Improves maintainability and code reusability
- Located in `Playwright/pages/`

### API Testing Layer
- `APIUtils` class in `apiBaseFramework.py`
- Handles authentication and order creation
- Supports parametrized testing with multiple users

### BDD Framework
- Uses `pytest-bdd` for Gherkin-style tests
- Feature files in `features/` directory
- Shared state management between steps

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install Playwright browsers:
```bash
playwright install
```

3. Configure test credentials in `Playwright/data/credentials.json`:
```json
{
  "user_credentials": [
    {
      "userEmail": "your-email@example.com",
      "userPassword": "your-password"
    }
  ]
}
```

## 📝 Running Tests

### Run all tests with Chrome browser:
```bash
pytest Playwright/tests/ --browser_name chrome
```

### Run smoke tests:
```bash
pytest Playwright/tests/ -m smoke
```

### Run specific test file:
```bash
pytest Playwright/tests/test_framework.py -v
```

### Run BDD tests:
```bash
pytest Playwright/tests/test_bddFramework.py -v
```

### Run tests in headless mode:
```bash
pytest Playwright/tests/ --headless
```

### Run tests with slow motion (for debugging):
```bash
pytest Playwright/tests/ --slow_motion 1000
```

### Run with Firefox browser:
```bash
pytest Playwright/tests/ --browser_name firefox
```

### Run tests in parallel (requires pytest-xdist):
```bash
pytest Playwright/tests/ -n auto
```

### Generate HTML report:
```bash
pytest Playwright/tests/ --html=Reports/report.html
```

## 🧪 Test Types

### E2E Tests (`test_framework.py`)
- Full workflow tests combining API and UI
- Creates order via API, verifies via UI
- Parametrized with multiple users

### BDD Tests (`test_bddFramework.py`)
- Gherkin-style scenarios
- Readable for non-technical stakeholders
- Feature file: `features/orderTransaction.feature`

### Playwright Tests (`playwrightTests/test_playwright.py`)
- Basic automation examples
- Locator demonstrations
- Browser launch and navigation tests

## 📚 Key Features

### Logging
- Comprehensive logging throughout the framework
- Configurable log levels
- Logs written to console and `tests.log` file

### Error Handling
- Try-catch blocks with meaningful error messages
- Automatic browser cleanup
- Detailed assertion failures

### Wait Conditions
- Explicit waits with timeout handling
- Network idle waits for page loads
- Element visibility checks

### Helper Functions
```python
from config.helper import load_json_file, get_credentials_from_json, retry_operation
```

## 🔧 Configuration

### Command-Line Options
- `--browser_name` - Browser selection (chrome, firefox, webkit)
- `--url_name` - Base application URL
- `--headless` - Run in headless mode
- `--slow_motion` - Delay between actions (milliseconds)

### Environment Variables
```bash
export BASE_URL="https://example.com"
export LOG_LEVEL="DEBUG"
```

## 📖 Page Objects Usage

### Login Page
```python
from pages.login import LoginPage

login_page = LoginPage(page)
login_page.navigate()
dashboard_page = login_page.login("user@example.com", "password")
```

### Dashboard Page
```python
dashboard_page.is_dashboard_loaded()
orders_page = dashboard_page.selectOrdersNavLink()
dashboard_page.logout()
```

### Orders History Page
```python
orders_page.is_orders_page_loaded()
order_id_list = orders_page.get_all_order_ids()
order_details = orders_page.selectOrder(order_id)
```

### Order Details Page
```python
order_details.is_order_details_page_loaded()
order_details.verifyOrderMessage()
message = order_details.get_order_confirmation_text()
```

## 🔌 API Utilities Usage

```python
from utils.apiBaseFramework import APIUtils

api = APIUtils()

# Get authentication token
token = api.getToken(playwright, {"userEmail": "...", "userPassword": "..."})

# Create order
order_id = api.createOrder(playwright, user_credentials)

# Get orders
orders = api.getOrders(playwright, user_credentials)
```

## 📊 Test Markers

Tests are categorized using pytest markers:

```bash
# Run smoke tests
pytest -m smoke

# Run regression tests
pytest -m regression

# Run BDD tests
pytest -m bdd

# Run API tests
pytest -m api

# Run UI tests
pytest -m ui

# Skip slow tests
pytest -m "not slow"
```

## 🐛 Debugging

### Enable verbose output:
```bash
pytest -vv
```

### Run with debugger breakpoints:
```bash
pytest --pdb
```

### Show print statements:
```bash
pytest -s
```

### Run single test with debugging:
```bash
pytest Playwright/tests/test_framework.py::test_e2e_web_api -s --pdb
```

## 📝 Writing New Tests

### E2E Test Template
```python
@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_new_flow(playwright: Playwright, browserInstance, user_credentials):
    """Test description"""
    try:
        # Setup
        login_page = LoginPage(browserInstance)
        login_page.navigate()
        
        # Actions
        dashboard = login_page.login(user_credentials["userEmail"], user_credentials["userPassword"])
        
        # Assertions
        assert dashboard.is_dashboard_loaded()
        
    except Exception as e:
        logger.error(f"Test failed: {e}")
        raise
```

### BDD Step Template
```python
@given(parsers.parse('user is logged in with {username}'))
def user_logged_in(browserInstance, username, shared_data):
    login_page = LoginPage(browserInstance)
    login_page.navigate()
    dashboard = login_page.login(username, "password")
    shared_data['dashboard'] = dashboard
    assert Dashboard.is_dashboard_loaded()
```

## 🔄 Continuous Integration

### GitHub Actions Example
```yaml
name: Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: playwright install
      - run: pytest Playwright/tests/ --html=report.html
```

## 📖 Best Practices

1. **Use Page Objects** - Encapsulate UI interactions
2. **Add Logging** - Track test execution flow
3. **Wait Explicitly** - Avoid flaky tests with proper waits
4. **Parametrize Tests** - Test multiple scenarios
5. **Handle Errors** - Provide meaningful error messages
6. **Keep Tests Independent** - No test should depend on another
7. **Use Fixtures** - Share setup/teardown code
8. **Document Tests** - Add docstrings explaining test purpose

## 🚨 Common Issues

### Playwright browsers not found
```bash
playwright install
```

### Timeout errors
- Increase timeout in fixture or specific waits
- Check if element visibility conditions are correct

### Element not found
- Verify selectors in page objects
- Add logging to debug selector paths

### Test data not loading
- Verify credentials.json path
- Check JSON syntax

## 📞 Support & Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [pytest-bdd Documentation](https://pytest-bdd.readthedocs.io/)

## 📄 License

This project is provided as-is for testing purposes.

---

**Last Updated:** May 2026
**Framework Version:** 2.0 (Improved)
