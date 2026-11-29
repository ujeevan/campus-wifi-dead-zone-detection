
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting Campus Wi-Fi project from GitHub'
                checkout scm
            }
        }

        stage('Validate Project') {
            steps {
                echo 'Checking project files...'

                bat '''
                    if not exist app.py exit /b 1
                    if not exist requirements.txt exit /b 1
                    if not exist templates exit /b 1
                    if not exist static exit /b 1
                '''
            }
        }

        stage('Build Status') {
            steps {
                echo 'Campus Wi-Fi project validation successful!'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed. Check the console output.'
        }
    }
}
