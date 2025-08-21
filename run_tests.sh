#!/bin/bash

# API Automation Test Runner Script
# This script provides convenient commands to run tests locally

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
TEST_SUITE="all"
PARALLEL=false
GENERATE_REPORT=false
CLEANUP=false

# Help function
show_help() {
    echo -e "${BLUE}API Automation Test Runner${NC}"
    echo ""
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  -s, --suite SUITE       Test suite to run (all|smoke|regression|api) [default: all]"
    echo "  -p, --parallel          Run tests in parallel"
    echo "  -r, --report            Generate and serve Allure report"
    echo "  -c, --cleanup           Clean previous test results"
    echo "  -h, --help              Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 --suite smoke --parallel"
    echo "  $0 --suite regression --report"
    echo "  $0 --cleanup --suite all --parallel --report"
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -s|--suite)
            TEST_SUITE="$2"
            shift 2
            ;;
        -p|--parallel)
            PARALLEL=true
            shift
            ;;
        -r|--report)
            GENERATE_REPORT=true
            shift
            ;;
        -c|--cleanup)
            CLEANUP=true
            shift
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        *)
            echo -e "${RED}Unknown option: $1${NC}"
            show_help
            exit 1
            ;;
    esac
done

# Validate test suite
case $TEST_SUITE in
    all|smoke|regression|api)
        ;;
    *)
        echo -e "${RED}Invalid test suite: $TEST_SUITE${NC}"
        echo "Valid options: all, smoke, regression, api"
        exit 1
        ;;
esac

echo -e "${BLUE}API Automation Test Runner${NC}"
echo "=============================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment not found. Creating...${NC}"
    python3 -m venv venv
fi

# Activate virtual environment
echo -e "${BLUE}Activating virtual environment...${NC}"
source venv/bin/activate

# Install/update dependencies
echo -e "${BLUE}Installing dependencies...${NC}"
pip install -r requirements.txt

# Setup environment
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}Environment file not found. Creating from template...${NC}"
    cp .env.example .env
fi

# Cleanup if requested
if [ "$CLEANUP" = true ]; then
    echo -e "${BLUE}Cleaning previous test results...${NC}"
    rm -rf allure-results/*
    rm -rf reports/*
    mkdir -p allure-results reports
fi

# Prepare pytest arguments
PYTEST_ARGS=""

# Add marker selection
case $TEST_SUITE in
    smoke)
        PYTEST_ARGS="-m smoke"
        ;;
    regression)
        PYTEST_ARGS="-m regression"
        ;;
    api)
        PYTEST_ARGS="-m api"
        ;;
    all)
        PYTEST_ARGS=""
        ;;
esac

# Add parallel execution if enabled
if [ "$PARALLEL" = true ]; then
    PYTEST_ARGS="$PYTEST_ARGS -n auto"
    echo -e "${BLUE}Parallel execution enabled${NC}"
fi

# Run tests
echo -e "${BLUE}Running $TEST_SUITE tests...${NC}"
echo "Command: pytest $PYTEST_ARGS"
echo ""

pytest $PYTEST_ARGS \
    --alluredir=allure-results \
    --html=reports/report.html \
    --self-contained-html \
    --junitxml=reports/junit.xml \
    --json-report \
    --json-report-file=reports/report.json \
    -v

# Check test results
TEST_EXIT_CODE=$?

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}✅ All tests passed!${NC}"
else
    echo -e "${YELLOW}⚠️  Some tests failed. Check the reports for details.${NC}"
fi

# Generate and serve Allure report if requested
if [ "$GENERATE_REPORT" = true ]; then
    echo -e "${BLUE}Checking Allure installation...${NC}"
    
    if ! command -v allure &> /dev/null; then
        echo -e "${YELLOW}Allure not found. Please install Allure commandline tool.${NC}"
        echo "Installation instructions:"
        echo "  macOS: brew install allure"
        echo "  Linux: Download from https://github.com/allure-framework/allure2/releases"
        echo "  Windows: Download from https://github.com/allure-framework/allure2/releases"
    else
        echo -e "${BLUE}Generating Allure report...${NC}"
        cp environment.properties allure-results/
        allure serve allure-results
    fi
fi

# Print summary
echo ""
echo -e "${BLUE}Test Execution Summary${NC}"
echo "======================"
echo "Test Suite: $TEST_SUITE"
echo "Parallel: $PARALLEL"
echo "Report Generated: $GENERATE_REPORT"
echo ""

if [ -f "reports/report.json" ]; then
    echo -e "${BLUE}Test Results:${NC}"
    python3 -c "
import json
try:
    with open('reports/report.json', 'r') as f:
        data = json.load(f)
    
    print(f'Total Tests: {data[\"summary\"][\"total\"]}')
    print(f'Passed: {data[\"summary\"].get(\"passed\", 0)}')
    print(f'Failed: {data[\"summary\"].get(\"failed\", 0)}')
    print(f'Skipped: {data[\"summary\"].get(\"skipped\", 0)}')
    print(f'Duration: {data[\"duration\"]:.2f} seconds')
except Exception as e:
    print(f'Could not parse test results: {e}')
"
fi

echo ""
echo -e "${BLUE}Reports available:${NC}"
echo "  HTML Report: reports/report.html"
echo "  JUnit XML: reports/junit.xml"
echo "  JSON Report: reports/report.json"
if [ -d "allure-results" ] && [ "$(ls -A allure-results)" ]; then
    echo "  Allure Results: allure-results/"
fi

exit $TEST_EXIT_CODE