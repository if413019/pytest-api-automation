pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.9'
        VIRTUAL_ENV = 'venv'
        ALLURE_RESULTS_DIR = 'allure-results'
        ALLURE_REPORT_DIR = 'allure-report'
    }
    
    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 30, unit: 'MINUTES')
        timestamps()
    }
    
    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: ['all', 'smoke', 'regression', 'api'],
            description: 'Select test suite to run'
        )
        choice(
            name: 'ENVIRONMENT',
            choices: ['production', 'staging', 'development'],
            description: 'Target environment'
        )
        booleanParam(
            name: 'PARALLEL_EXECUTION',
            defaultValue: true,
            description: 'Run tests in parallel'
        )
    }
    
    stages {
        stage('Checkout') {
            steps {
                script {
                    echo "Checking out code from repository"
                    checkout scm
                }
            }
        }
        
        stage('Environment Setup') {
            steps {
                script {
                    echo "Setting up Python environment"
                    sh '''
                        # Install Python if not available
                        python3 --version || {
                            echo "Python not found. Installing Python ${PYTHON_VERSION}"
                            # Add Python installation commands based on your OS
                        }
                        
                        # Create virtual environment
                        python3 -m venv ${VIRTUAL_ENV}
                        
                        # Activate virtual environment and install dependencies
                        . ${VIRTUAL_ENV}/bin/activate
                        pip install --upgrade pip
                        pip install -r requirements.txt
                        
                        # Verify installation
                        pip list
                    '''
                }
            }
        }
        
        stage('Environment Configuration') {
            steps {
                script {
                    echo "Configuring environment for ${params.ENVIRONMENT}"
                    sh '''
                        # Copy environment-specific configuration
                        if [ ! -f .env ]; then
                            cp .env.example .env
                        fi
                        
                        # Set environment-specific variables
                        case "${ENVIRONMENT}" in
                            "production")
                                echo "BASE_URL=https://jsonplaceholder.typicode.com" > .env
                                ;;
                            "staging")
                                echo "BASE_URL=https://staging.jsonplaceholder.typicode.com" > .env
                                ;;
                            "development")
                                echo "BASE_URL=https://dev.jsonplaceholder.typicode.com" > .env
                                ;;
                        esac
                        
                        echo "API_TIMEOUT=30" >> .env
                        echo "RETRY_COUNT=3" >> .env
                        echo "LOG_LEVEL=INFO" >> .env
                        
                        cat .env
                    '''
                }
            }
        }
        
        stage('Pre-Test Validation') {
            steps {
                script {
                    echo "Validating test environment and dependencies"
                    sh '''
                        . ${VIRTUAL_ENV}/bin/activate
                        
                        # Validate pytest installation
                        pytest --version
                        
                        # Validate allure installation
                        pip show allure-pytest
                        
                        # Create necessary directories
                        mkdir -p ${ALLURE_RESULTS_DIR}
                        mkdir -p ${ALLURE_REPORT_DIR}
                        mkdir -p reports
                        
                        # Clean previous results
                        rm -rf ${ALLURE_RESULTS_DIR}/*
                        rm -rf reports/*
                    '''
                }
            }
        }
        
        stage('Run Tests') {
            steps {
                script {
                    echo "Running ${params.TEST_SUITE} tests"
                    sh '''
                        . ${VIRTUAL_ENV}/bin/activate
                        
                        # Determine pytest arguments based on parameters
                        PYTEST_ARGS=""
                        
                        # Add marker selection
                        case "${TEST_SUITE}" in
                            "smoke")
                                PYTEST_ARGS="-m smoke"
                                ;;
                            "regression")
                                PYTEST_ARGS="-m regression"
                                ;;
                            "api")
                                PYTEST_ARGS="-m api"
                                ;;
                            "all")
                                PYTEST_ARGS=""
                                ;;
                        esac
                        
                        # Add parallel execution if enabled
                        if [ "${PARALLEL_EXECUTION}" = "true" ]; then
                            PYTEST_ARGS="${PYTEST_ARGS} -n auto"
                        fi
                        
                        # Run tests with allure reporting
                        pytest ${PYTEST_ARGS} \
                            --alluredir=${ALLURE_RESULTS_DIR} \
                            --html=reports/report.html \
                            --self-contained-html \
                            --junitxml=reports/junit.xml \
                            --json-report \
                            --json-report-file=reports/report.json \
                            -v \
                            || true
                        
                        # Copy environment properties for allure
                        cp environment.properties ${ALLURE_RESULTS_DIR}/
                    '''
                }
            }
            post {
                always {
                    // Archive test results
                    archiveArtifacts artifacts: 'reports/**/*', allowEmptyArchive: true
                    
                    // Publish JUnit test results
                    publishTestResults testResultsPattern: 'reports/junit.xml'
                    
                    // Publish HTML reports
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports',
                        reportFiles: 'report.html',
                        reportName: 'HTML Test Report'
                    ])
                }
            }
        }
        
        stage('Generate Allure Report') {
            steps {
                script {
                    echo "Generating Allure report"
                    sh '''
                        # Install Allure commandline if not present
                        if ! command -v allure &> /dev/null; then
                            echo "Installing Allure commandline"
                            # For Ubuntu/Debian
                            wget -O allure.tgz https://github.com/allure-framework/allure2/releases/download/2.24.0/allure-2.24.0.tgz
                            tar -xzf allure.tgz
                            sudo mv allure-2.24.0 /opt/allure
                            sudo ln -s /opt/allure/bin/allure /usr/local/bin/allure
                        fi
                        
                        # Generate Allure report
                        allure generate ${ALLURE_RESULTS_DIR} -o ${ALLURE_REPORT_DIR} --clean
                        
                        # List generated files
                        ls -la ${ALLURE_REPORT_DIR}
                    '''
                }
            }
        }
        
        stage('Publish Allure Report') {
            steps {
                script {
                    echo "Publishing Allure report to Jenkins"
                    allure([
                        includeProperties: false,
                        jdk: '',
                        properties: [],
                        reportBuildPolicy: 'ALWAYS',
                        results: [[path: env.ALLURE_RESULTS_DIR]]
                    ])
                }
            }
        }
        
        stage('Test Results Analysis') {
            steps {
                script {
                    echo "Analyzing test results"
                    sh '''
                        . ${VIRTUAL_ENV}/bin/activate
                        
                        # Parse test results from JSON report
                        if [ -f "reports/report.json" ]; then
                            python3 -c "
import json
with open('reports/report.json', 'r') as f:
    data = json.load(f)
    
print(f'Test Summary:')
print(f'Total Tests: {data[\"summary\"][\"total\"]}')
print(f'Passed: {data[\"summary\"].get(\"passed\", 0)}')
print(f'Failed: {data[\"summary\"].get(\"failed\", 0)}')
print(f'Skipped: {data[\"summary\"].get(\"skipped\", 0)}')
print(f'Duration: {data[\"duration\"]} seconds')
"
                        fi
                    '''
                }
            }
        }
    }
    
    post {
        always {
            echo 'Pipeline completed'
            
            // Clean up workspace but keep reports
            sh '''
                rm -rf ${VIRTUAL_ENV}
                rm -f .env
            '''
        }
        success {
            echo 'All tests passed successfully!'
            
            // Send success notification
            script {
                if (env.CHANGE_ID) {
                    // For Pull Requests
                    pullRequest.comment("✅ API tests passed successfully!")
                }
            }
        }
        failure {
            echo 'Tests failed!'
            
            // Send failure notification
            script {
                if (env.CHANGE_ID) {
                    // For Pull Requests
                    pullRequest.comment("❌ API tests failed. Check the Allure report for details.")
                }
            }
        }
        unstable {
            echo 'Tests completed with some failures'
        }
    }
}