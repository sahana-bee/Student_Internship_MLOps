
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting project from GitHub...'
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'python -m unittest test_app.py'
            }
        }

    }

    post {
        success {
            echo 'Student Internship MLOps build successful!'
        }

        failure {
            echo 'Build failed. Check the console output.'
        }
    }
}
