
pipeline {

    agent any

    environment {
        VENV = '.venv'
    }

    stages {

        // 1. Отримання коду з GitHub
        stage('Checkout') {
            steps {
                checkout scm

                echo 'Source code successfully downloaded.'
            }
        }

        // 2. Статичний аналіз коду
        stage('Static Code Analysis') {
            steps {
                sh '''
                    python3 -m venv $VENV
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install pylint
                '''

                sh '''
                    .venv/bin/pylint \
                    --disable=C,R \
                    --fail-under=5.0 \
                    features/steps/ pages/
                '''
            }
        }

        // 3. Встановлення залежностей
        stage('Install Dependencies') {
            steps {
                sh '''
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        // 4. Запуск автоматизованих тестів
        stage('Run UI Tests') {
            steps {
                script {
                    catchError(
                        buildResult: 'UNSTABLE',
                        stageResult: 'FAILURE'
                    ) {
                        sh '''
                            .venv/bin/behave \
                            -f allure_behave.formatter:AllureFormatter \
                            -o allure-results
                        '''
                    }
                }
            }
        }
    }

    // Формування звіту після завершення Pipeline
    post {

        always {
            allure(
                includeProperties: false,
                jdk: '',
                results: [[path: 'allure-results']]
            )
        }

        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console output.'
        }

        unstable {
            echo 'Pipeline completed with test failures.'
        }
    }
}
