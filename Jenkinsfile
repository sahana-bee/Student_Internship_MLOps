
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\SHREYA\\AppData\\Local\\Python\\pythoncore-3.13-64\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting project from GitHub...'
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m unittest test_app.py'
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
