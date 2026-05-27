pipeline {
    agent any

    parameters {
        choice(name: 'BROWSER', choices: ['chrome', 'firefox', 'webkit'], description: 'Select browser')
        booleanParam(name: 'HEADLESS', defaultValue: true, description: 'Run in headless mode')
        choice(name: 'LOG_LEVEL', choices: ['INFO', 'DEBUG', 'WARNING'], description: 'Log level')
    }

    environment {
        PYTHON_VERSION = '3.11'
        VENV_DIR = '.venv'
        REPORTS_DIR = 'Reports'
        TIMESTAMP = sh(returnStdout: true, script: "date +%Y%m%d_%H%M%S").trim()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo "Checked out from: ${GIT_URL}"
            }
        }

        stage('Setup Environment') {
            steps {
                script {
                    echo "Setting up Python environment..."
                    sh '''
                        python -m venv ${VENV_DIR}
                        . ${VENV_DIR}/bin/activate
                        python -m pip install --upgrade pip
                        pip install -r requirements.txt
                        playwright install
                    '''
                }
            }
        }

        stage('Pre-Test Checks') {
            parallel {
                stage('Code Quality') {
                    steps {
                        script {
                            sh '''
                                . ${VENV_DIR}/bin/activate
                                pip install pylint flake8 > /dev/null 2>&1 || true
                                echo "Running code quality checks..."
                                pylint Playwright/ --exit-zero --output-format=json > ${REPORTS_DIR}/pylint-report.json || true
                                flake8 Playwright/ --format=json > ${REPORTS_DIR}/flake8-report.json || true
                            '''
                        }
                    }
                }

                stage('Security Check') {
                    steps {
                        script {
                            sh '''
                                . ${VENV_DIR}/bin/activate
                                pip install bandit safety > /dev/null 2>&1 || true
                                echo "Running security checks..."
                                bandit -r Playwright/ -f json -o ${REPORTS_DIR}/bandit-report.json || true
                            '''
                        }
                    }
                }
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    echo "Running tests with browser: ${params.BROWSER}"
                    sh '''
                        . ${VENV_DIR}/bin/activate
                        
                        HEADLESS_FLAG=""
                        if [ "${HEADLESS}" == "true" ]; then
                            HEADLESS_FLAG="--headless"
                        fi
                        
                        pytest Playwright/tests/ \\
                            --browser_name ${BROWSER} \\
                            ${HEADLESS_FLAG} \\
                            --html=Reports/report-${TIMESTAMP}.html \\
                            --self-contained-html \\
                            --junitxml=Reports/junit-${TIMESTAMP}.xml \\
                            -v \\
                            --tb=short \\
                            || TEST_STATUS=$?
                        
                        echo "Test Status: ${TEST_STATUS:-0}"
                    '''
                }
            }
        }

        stage('Coverage Analysis') {
            steps {
                script {
                    sh '''
                        . ${VENV_DIR}/bin/activate
                        pip install pytest-cov coverage > /dev/null 2>&1 || true
                        
                        pytest Playwright/tests/ \\
                            --headless \\
                            --cov=Playwright \\
                            --cov-report=html:${REPORTS_DIR}/coverage \\
                            --cov-report=json:${REPORTS_DIR}/coverage.json \\
                            --cov-report=term-missing \\
                            || true
                    '''
                }
            }
        }

        stage('Allure Report') {
            steps {
                script {
                    sh '''
                        . ${VENV_DIR}/bin/activate
                        pip install allure-pytest > /dev/null 2>&1 || true
                        
                        pytest Playwright/tests/ \\
                            --headless \\
                            --alluredir=${REPORTS_DIR}/allure-results \\
                            || true
                    '''
                }
            }
        }
    }

    post {
        always {
            // Archive reports
            archiveArtifacts artifacts: 'Reports/**', allowEmptyArchive: true
            
            // Publish test results
            junit testResults: 'Reports/junit-*.xml', allowEmptyResults: true
            
            // Publish HTML report
            publishHTML([
                reportDir: 'Reports',
                reportFiles: "report-${env.TIMESTAMP}.html",
                reportName: "Test Report - ${env.TIMESTAMP}",
                alwaysLinkToLastBuild: true,
                keepAll: true
            ])
            
            // Publish coverage report
            publishHTML([
                reportDir: 'Reports/coverage',
                reportFiles: 'index.html',
                reportName: 'Coverage Report',
                alwaysLinkToLastBuild: false,
                keepAll: true
            ])
            
            // Cleanup
            sh '''
                if [ -d "${VENV_DIR}" ]; then
                    rm -rf ${VENV_DIR}
                fi
            '''
        }

        success {
            echo '✅ Tests passed successfully!'
            // Send notification
            sh 'echo "Build Status: SUCCESS" > build_status.txt'
        }

        failure {
            echo '❌ Tests failed!'
            // Send notification
            sh 'echo "Build Status: FAILURE" > build_status.txt'
        }

        unstable {
            echo '⚠️ Tests unstable'
            sh 'echo "Build Status: UNSTABLE" > build_status.txt'
        }
    }
}
