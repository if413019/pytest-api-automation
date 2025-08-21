# API Automation Testing with Pytest and Allure

This project demonstrates API automation testing using Python, pytest, and Allure reporting with Jenkins CI/CD integration.

## Features

- **API Testing**: Comprehensive API tests using pytest and requests
- **Allure Reporting**: Rich test reports with detailed steps and attachments
- **Jenkins Integration**: Complete CI/CD pipeline with JCasC support
- **Parallel Execution**: Support for parallel test execution using pytest-xdist
- **Multiple Environments**: Configuration for different test environments
- **Test Categories**: Organized tests with markers (smoke, regression, api)

## Project Structure

```
demo-pytest-automation/
├── config/
│   └── config.py                 # Configuration management
├── tests/
│   ├── conftest.py              # Pytest fixtures and configuration
│   ├── test_posts.py            # Posts API tests
│   ├── test_users.py            # Users API tests
│   └── test_comments.py         # Comments API tests
├── utils/
│   └── api_client.py            # HTTP client with Allure integration
├── reports/                     # Test reports directory
├── allure-results/              # Allure test results
├── requirements.txt             # Python dependencies
├── pytest.ini                  # Pytest configuration
├── Jenkinsfile                  # Jenkins pipeline definition
├── .env.example                 # Environment variables template
├── allure.properties           # Allure configuration
└── environment.properties      # Environment info for Allure
```

## Setup

### Local Development

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd demo-pytest-automation
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

### Jenkins Setup

1. **Install required Jenkins plugins**:
   - Allure Jenkins Plugin
   - Pipeline Plugin
   - HTML Publisher Plugin
   - JUnit Plugin

2. **Create a new Pipeline job**:
   - Point to this repository
   - Use Jenkinsfile from repository

3. **Configure Jenkins with JCasC** (optional):
   Add this job configuration to your JCasC YAML.

## Running Tests

### Local Execution

```bash
# Run all tests
pytest

# Run smoke tests only
pytest -m smoke

# Run with parallel execution
pytest -n auto

# Generate Allure report
allure serve allure-results
```

### Jenkins Execution

The pipeline supports several parameters:
- **TEST_SUITE**: Choose between 'all', 'smoke', 'regression', 'api'
- **ENVIRONMENT**: Select target environment
- **PARALLEL_EXECUTION**: Enable/disable parallel test execution

## Test Reports

### Allure Reports
- Detailed test execution reports
- Step-by-step test breakdown
- Request/Response logging
- Environment information
- Test categories and severities

### HTML Reports
- Pytest HTML reports
- JUnit XML for Jenkins integration
- JSON reports for programmatic analysis

## API Under Test

This project tests the JSONPlaceholder API (https://jsonplaceholder.typicode.com):
- **Posts**: CRUD operations on blog posts
- **Users**: User management and related data
- **Comments**: Comment management and filtering

## Test Categories

- **@pytest.mark.smoke**: Critical path tests
- **@pytest.mark.regression**: Comprehensive regression tests
- **@pytest.mark.api**: All API-related tests
- **@pytest.mark.slow**: Tests that take longer to execute

## Jenkins Pipeline Features

1. **Environment Setup**: Automatic Python environment creation
2. **Dependency Management**: Automatic pip package installation
3. **Parallel Execution**: Optional parallel test execution
4. **Multiple Reports**: HTML, JUnit, JSON, and Allure reports
5. **Environment Configuration**: Support for multiple target environments
6. **Cleanup**: Automatic workspace cleanup
7. **Notifications**: PR comments and build notifications

## Allure Report Features

- Test execution timeline
- Test case breakdown with steps
- Environment information
- Request/Response details
- Failure screenshots and logs
- Test categorization and filtering

## Contributing

1. Add new test files in the `tests/` directory
2. Use appropriate pytest markers
3. Follow the existing code structure
4. Update requirements.txt if adding new dependencies
5. Ensure tests pass locally before committing

## Troubleshooting

### Common Issues

1. **Python not found**: Ensure Python 3.9+ is installed
2. **Virtual environment issues**: Try recreating the virtual environment
3. **Allure command not found**: Install Allure commandline tool
4. **Jenkins permission issues**: Ensure Jenkins has proper permissions for workspace

### Jenkins Specific

1. **Plugin missing**: Install required Jenkins plugins
2. **Allure not working**: Verify Allure plugin configuration
3. **Workspace issues**: Check Jenkins workspace permissions