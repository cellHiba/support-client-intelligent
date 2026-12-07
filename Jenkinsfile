pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Recuperation du code source'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Preparation de l environnement Python'

                sh '''
                    python3 --version
                    python3 -m venv venv
                    venv/bin/pip install --upgrade pip
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Execution des tests Python'

                sh '''
                    mkdir -p reports

                    venv/bin/pytest tests/ -v \
                        --junitxml=reports/junit.xml
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'reports/*.xml',
                             fingerprint: true
        }
    }
}
