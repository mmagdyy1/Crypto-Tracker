pipeline {
    agent any

    environment {
        IMAGE_NAME = "crypto-tracker"
        CONTAINER_NAME = "crypto-app"
        PORT = "8501"
    }

    stages {
        stage('Checkout') {
            steps {
                
                git branch: 'main', url: 'https://github.com/mmagdyy1/Crypto-Tracker.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME} .'
            }
        }

        stage('Test') {
            steps {
                sh '''
                    pip3 install requests pytest --break-system-packages
                    python3 -m pytest tests/ -v
                '''
            }
        }

        stage('Stop & Remove Old Container') {
            steps {
                sh '''
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker run -d --name ${CONTAINER_NAME} -p ${PORT}:8501 ${IMAGE_NAME}'
            }
        }

        stage('Health Check') {
            steps {
                sh 'sleep 5'
                sh 'docker ps | grep ${CONTAINER_NAME}'
                sh 'echo "Crypto App is running at http://localhost:${PORT}"'
            }
        }
    }

    post {
        success { 
            echo '✅ Crypto Dashboard Deployed Successfully!' 
        }
        failure { 
            echo '❌ Pipeline failed! Check the logs.' 
        }
    }
}