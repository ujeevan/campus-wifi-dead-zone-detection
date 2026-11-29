
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Fetching code from GitHub'
                checkout scm
            }
        }

        stage('Validate Project') {
            steps {
                echo 'Validating project files'
                bat '''
                    if not exist app.py exit /b 1
                    if not exist requirements.txt exit /b 1
                    if not exist templates exit /b 1
                    if not exist static exit /b 1
                    if not exist Dockerfile exit /b 1
                '''
            }
        }

       stage('Check Docker') {
    steps {
        bat '"C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" version'
    }
}

stage('Build Docker Image') {
    steps {
        bat '"C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t campus-wifi-app:latest .'
    }
}

stage('Deploy Application') {
    steps {
        echo 'Deploying Campus Wi-Fi application...'

        bat '''
            "C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" rm -f campus-wifi-container 2>NUL
            "C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" run -d --name campus-wifi-container -p 5000:5000 -v campus-wifi-data:/app/instance --restart unless-stopped campus-wifi-app:latest
        '''
    }
}

    }

    post {
        success {
            echo 'SUCCESS: Campus Wi-Fi Docker image built!'
        }
        failure {
            echo 'FAILED: Check the pipeline console output.'
        }
    }
}

pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Fetching code from GitHub'
                checkout scm
            }
        }

        stage('Validate Project') {
            steps {
                echo 'Validating project files'

                bat '''
                    if not exist app.py exit /b 1
                    if not exist requirements.txt exit /b 1
                    if not exist templates exit /b 1
                    if not exist static exit /b 1
                    if not exist Dockerfile exit /b 1
                '''
            }
        }

        stage('Check Docker') {
            steps {
                bat '"C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" version'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t campus-wifi-app:latest .'
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Campus Wi-Fi application...'

                bat '''
                    "C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" rm -f campus-wifi-container 2>NUL
                    "C:/Users/Jeevan/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" run -d --name campus-wifi-container -p 5000:5000 -v campus-wifi-data:/app/instance --restart unless-stopped campus-wifi-app:latest
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Campus Wi-Fi application deployed!'
        }

        failure {
            echo 'FAILED: Check the pipeline console output.'
        }
    }
}
