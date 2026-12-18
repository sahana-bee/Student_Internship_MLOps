
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\SHREYA\\AppData\\Local\\Python\\pythoncore-3.13-64\\python.exe'
        MLFLOW_TRACKING_URI = 'http://127.0.0.1:5001'
        DOCKER_IMAGE = 'student-internship-mlops:latest'
        DOCKER_CONTAINER = 'student-internship-app'

        // Fix MLflow Unicode encoding error
        PYTHONIOENCODING = 'utf-8'
        PYTHONUTF8 = '1'
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting project from GitHub...'
                checkout scm
            }
        }

        stage('Check Python and Docker') {
            steps {
                bat '"%PYTHON%" --version'
                bat 'docker --version'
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

        stage('MLflow Model Training') {
            steps {
                echo 'Training model and logging metrics to MLflow...'
                bat '"%PYTHON%" train_model.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %DOCKER_IMAGE% .'
            }
        }

        stage('Deploy Docker Container') {
            steps {
                bat 'docker rm -f %DOCKER_CONTAINER% || exit /b 0'
                bat 'docker run -d --name %DOCKER_CONTAINER% -p 5002:5000 %DOCKER_IMAGE%'
            }
        }
    }

    post {
        success {
            echo 'Student Internship MLOps CI/CD Pipeline Successful!'
            echo 'MLflow: http://localhost:5001'
            echo 'Application: http://localhost:5002'
        }

        failure {
            echo 'Build failed. Check the Console Output.'
        }
    }
}
