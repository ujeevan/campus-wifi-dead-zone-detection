pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting Campus Wi-Fi project code from GitHub'
                checkout scm
            }
        }

        stage('Validate Project') {
            steps {
                echo 'Checking project files...'
                sh '''
                    test -f app.py
                    test -f requirements.txt
                    test -d templates
                    test -d static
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