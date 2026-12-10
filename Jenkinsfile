pipeline {
    agent any

    environment {
        APP_NAME = 'express-app'
        PORT = '3000'
        BACKEND_URL = 'http://127.0.0.1:5000'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'npm install'
                sh 'npm install --no-save pm2'
            }
        }

        stage('Validate Application') {
            steps {
                sh 'node --check server.js'
                echo 'Express application validation successful'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    export PORT=3000
                    export BACKEND_URL=http://127.0.0.1:5000

                    if npx pm2 describe express-app >/dev/null 2>&1; then
                        npx pm2 restart express-app --update-env
                    else
                        npx pm2 start server.js --name express-app --update-env
                    fi

                    npx pm2 save
                '''
            }
        }
    }

    post {
        success {
            echo 'Express application deployed successfully!'
        }

        failure {
            echo 'Express pipeline failed. Check console output.'
        }
    }
}
