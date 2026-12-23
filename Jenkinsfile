pipeline {
    agent any
    options { skipDefaultCheckout(true) }
    triggers { pollSCM('H/2 * * * *') }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install Dependencies') {
            steps {
                bat 'python -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }
        stage('Unit Testing') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest -v --junitxml=results.xml'
            }
            post {
                always { archiveArtifacts artifacts: 'results.xml', allowEmptyArchive: true }
            }
        }
    }
}
