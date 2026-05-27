#!/bin/bash
# Generate and serve reports
# Usage: ./scripts/generate_reports.sh [--serve]

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

SERVE=false

if [ "$1" == "--serve" ]; then
    SERVE=true
fi

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}Report Generation${NC}"
echo -e "${BLUE}================================${NC}"

# Check if Reports directory exists
if [ ! -d "Reports" ]; then
    echo -e "${RED}❌ Reports directory not found!${NC}"
    echo "Run tests first with: ./scripts/run_tests.sh"
    exit 1
fi

# Generate Allure report if results exist
if [ -d "Reports/allure-results" ]; then
    echo -e "${YELLOW}Generating Allure report...${NC}"
    if command -v allure &> /dev/null; then
        allure generate Reports/allure-results -o Reports/allure-report --clean
        echo -e "${GREEN}✅ Allure report generated!${NC}"
    else
        echo -e "${YELLOW}⚠️  Allure CLI not installed${NC}"
        echo "Install with: npm install -g allure-commandline"
    fi
else
    echo -e "${YELLOW}⚠️  No Allure results found${NC}"
fi

# Generate coverage report if available
if [ -f "Reports/coverage.json" ]; then
    echo -e "${YELLOW}Coverage report available at: Reports/coverage/index.html${NC}"
fi

# Find latest HTML report
LATEST_REPORT=$(find Reports -name "report-*.html" -type f -print0 | xargs -0 ls -t | head -1 2>/dev/null || echo "")

if [ -z "$LATEST_REPORT" ]; then
    echo -e "${RED}❌ No HTML report found!${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Reports ready!${NC}\n"
echo -e "Reports location:"
echo -e "  Latest HTML: ${BLUE}${LATEST_REPORT}${NC}"
if [ -d "Reports/allure-report" ]; then
    echo -e "  Allure Report: ${BLUE}Reports/allure-report/index.html${NC}"
fi
if [ -d "Reports/coverage" ]; then
    echo -e "  Coverage: ${BLUE}Reports/coverage/index.html${NC}"
fi

# Serve reports if requested
if [ "$SERVE" = true ]; then
    echo -e "\n${YELLOW}Starting local server...${NC}"
    
    if command -v python3 &> /dev/null; then
        cd Reports
        python3 -m http.server 8000
    elif command -v python &> /dev/null; then
        cd Reports
        python -m SimpleHTTPServer 8000
    else
        echo -e "${RED}Python not found!${NC}"
        exit 1
    fi
fi
