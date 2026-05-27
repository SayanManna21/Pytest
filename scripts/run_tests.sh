#!/bin/bash
# Helper script to run tests with various configurations
# Usage: ./scripts/run_tests.sh <browser> [options]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
BROWSER="${1:-chrome}"
HEADLESS=true
PARALLEL=false
REPORT=true
COVERAGE=false
ALLURE=false
LOG_LEVEL="INFO"
SLOW_MOTION=0
PYTHON_VERSION=$(python --version | awk '{print $2}')

# Parse additional arguments
while [[ $# -gt 1 ]]; do
    case "$2" in
        --headless) HEADLESS=true; shift ;;
        --no-headless) HEADLESS=false; shift ;;
        --parallel) PARALLEL=true; shift ;;
        --coverage) COVERAGE=true; shift ;;
        --allure) ALLURE=true; shift ;;
        --slow-motion) SLOW_MOTION="$3"; shift 2 ;;
        --log-level) LOG_LEVEL="$3"; shift 2 ;;
        --no-report) REPORT=false; shift ;;
        *) shift ;;
    esac
done

# Print header
echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}Playwright Test Execution${NC}"
echo -e "${BLUE}================================${NC}"
echo -e "Browser: ${GREEN}${BROWSER}${NC}"
echo -e "Python: ${GREEN}${PYTHON_VERSION}${NC}"
echo -e "Headless: ${GREEN}${HEADLESS}${NC}"
echo -e "Parallel: ${GREEN}${PARALLEL}${NC}"
echo -e "Coverage: ${GREEN}${COVERAGE}${NC}"
echo -e "Allure: ${GREEN}${ALLURE}${NC}"
echo -e "Timestamp: ${GREEN}$(date '+%Y-%m-%d %H:%M:%S')${NC}"
echo -e "${BLUE}================================${NC}\n"

# Create reports directory
mkdir -p Reports

# Build pytest command
PYTEST_CMD="pytest Playwright/tests/ --browser_name ${BROWSER}"

# Add headless flag
if [ "$HEADLESS" = true ]; then
    PYTEST_CMD="$PYTEST_CMD --headless"
fi

# Add slow motion
if [ "$SLOW_MOTION" -gt 0 ]; then
    PYTEST_CMD="$PYTEST_CMD --slow_motion $SLOW_MOTION"
fi

# Add reporting
if [ "$REPORT" = true ]; then
    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    PYTEST_CMD="$PYTEST_CMD --html=Reports/report-${BROWSER}-${TIMESTAMP}.html --self-contained-html"
fi

# Add coverage
if [ "$COVERAGE" = true ]; then
    PYTEST_CMD="$PYTEST_CMD --cov=Playwright --cov-report=html:Reports/coverage --cov-report=term-missing"
fi

# Add allure
if [ "$ALLURE" = true ]; then
    PYTEST_CMD="$PYTEST_CMD --alluredir=Reports/allure-results"
fi

# Add parallel execution
if [ "$PARALLEL" = true ]; then
    PYTEST_CMD="$PYTEST_CMD -n auto"
fi

# Add verbose output
PYTEST_CMD="$PYTEST_CMD -v"

# Run tests
echo -e "${YELLOW}Running Command:${NC}"
echo -e "${BLUE}${PYTEST_CMD}${NC}\n"

if eval "$PYTEST_CMD"; then
    echo -e "\n${GREEN}✅ Tests passed successfully!${NC}"
    
    # Generate allure report if requested
    if [ "$ALLURE" = true ]; then
        echo -e "\n${YELLOW}Generating Allure report...${NC}"
        if command -v allure &> /dev/null; then
            allure generate Reports/allure-results -o Reports/allure-report --clean
            echo -e "${GREEN}✅ Allure report generated!${NC}"
            echo -e "Open: ${BLUE}Reports/allure-report/index.html${NC}"
        else
            echo -e "${RED}⚠️  Allure CLI not found. Install with: npm install -g allure-commandline${NC}"
        fi
    fi
    
    exit 0
else
    echo -e "\n${RED}❌ Tests failed!${NC}"
    exit 1
fi
