# 🚀 Quick Start Guide

Get your Playwright automation framework up and running in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
# Install Python packages
pip install -r requirements.txt

# Install Playwright browsers (takes a few minutes)
playwright install
```

## Step 2: Configure Test Users (1 minute)

Edit `Playwright/data/credentials.json`:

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

## Step 3: Setup Environment Variables (Optional)

Copy `.env.example` to `.env` and update values:

```bash
cp .env.example .env
```

## Step 4: Run Your First Test (2 minutes)

### Option A: Basic E2E Test
```bash
pytest Playwright/tests/test_framework.py -v --browser_name chrome
```

### Option B: BDD Test
```bash
pytest Playwright/tests/test_bddFramework.py -v
```

### Option C: Playwright Basics
```bash
pytest Playwright/playwrightTests/test_playwright.py -v
```

## Common Commands

### Run all tests
```bash
pytest Playwright/
```

### Run with different browsers
```bash
# Firefox
pytest --browser_name firefox

# Safari/WebKit
pytest --browser_name webkit
```

### Run in headless mode (no visual browser)
```bash
pytest --headless
```

### Debug - Show slow motion & logs
```bash
pytest -s --slow_motion 1000
```

### Generate HTML report
```bash
pytest --html=Reports/report.html
```

### Run specific test
```bash
pytest Playwright/tests/test_framework.py::test_e2e_web_api -v
```

## Project Structure Map

```
✅ Playwright/
  ├─ pages/          → UI page interactions (POM)
  ├─ utils/          → API utilities
  ├─ config/         → Constants & helpers
  ├─ tests/          → E2E & BDD tests
  ├─ data/           → Test credentials
  └─ conftest.py     → Test configuration

✅ requirements.txt  → Install with: pip install -r requirements.txt
✅ pytest.ini        → Pytest settings
✅ README.md         → Full documentation
```

## Test Types

| Type | Location | Run Command |
|------|----------|-------------|
| **E2E (API + UI)** | `tests/test_framework.py` | `pytest Playwright/tests/test_framework.py` |
| **BDD (Gherkin)** | `tests/test_bddFramework.py` | `pytest Playwright/tests/test_bddFramework.py` |
| **Playwright Demo** | `playwrightTests/` | `pytest Playwright/playwrightTests/` |

## What Each Test Does

### E2E Test
1. ✅ Creates an order via API
2. ✅ Logs into the application
3. ✅ Navigates to orders page
4. ✅ Finds the created order
5. ✅ Verifies success message

### BDD Test
- Same workflow but written in readable Gherkin syntax
- Great for stakeholders and documentation

### Playwright Demo
- Shows basic Playwright features
- Locator demonstrations
- Multi-browser examples

## Troubleshooting

### Issue: "Playwright browsers not installed"
```bash
playwright install
```

### Issue: "credentials.json not found"
- Check file path in test
- Ensure credentials.json exists in `Playwright/data/`

### Issue: "Element not found" error
- Run with `--slow_motion 2000` to slow down execution
- Run with `-s` flag to see more output
- Check selector in page object

### Issue: "Timeout waiting for element"
- Element may not be visible yet
- Try increasing wait timeout in page object
- Check if page navigated correctly

## Next Steps

1. **Read Full Documentation** → See `README.md`
2. **View Improvements** → See `IMPROVEMENTS.md`
3. **Write Your Own Test** → Copy test template
4. **Setup CI/CD** → See README.md CI section

## Key Features to Explore

✨ **Logging** - See detailed logs of test execution
📊 **Reports** - Generate HTML test reports
🔀 **Parallel Execution** - Run tests in parallel with `-n auto`
🎯 **Test Markers** - Organize tests with `@pytest.mark`
📝 **BDD** - Write tests in plain English
🔌 **Page Objects** - Reusable UI interactions
🚀 **API Testing** - Combined API + UI tests

## Pro Tips

💡 Use `pytest -v` for verbose output
💡 Use `pytest -s` to see print statements
💡 Use `--slow_motion 1000` when debugging
💡 Use `--headless` for faster CI/CD runs
💡 Use `-n auto` for parallel execution
💡 Use `--html=report.html` for nice reports

## Example Test Run

```bash
# Run with full setup
pytest Playwright/tests/test_framework.py -v --browser_name chrome --slow_motion 500

# Output shows:
# ✓ Playwright browserInstance fixture created
# ✓ E2E test started
# ✓ Order created via API: abc123
# ✓ Login successful
# ✓ Orders page loaded
# ✓ Order selected
# ✓ Success message verified: "Thank you for Shopping With Us"
# ✓ TEST PASSED
```

## Environment Variable Options

Add to `.env` file:

```env
# Application URLs
BASE_URL=https://rahulshettyacademy.com
CLIENT_URL=https://rahulshettyacademy.com/client

# Browser
BROWSER_NAME=chrome
HEADLESS=false

# Logging
LOG_LEVEL=INFO
```

---

**You're all set! Happy Testing! 🎉**

For detailed documentation, see `README.md`
For improvements details, see `IMPROVEMENTS.md`
