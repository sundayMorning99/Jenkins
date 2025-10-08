pipeline {
    agent any

    parameters{
        choice(name: 'DEPLOY_ENV', choices: ['development', 'staging', 'production'], description: 'Select deployment environment')
        }

    environment {
        APP_NAME = "Flask Jenkins Demo"
        IMAGE_NAME = "flask-jenkins-demo"
        CONTAINER_NAME = "flask-demo-container"
    }

    stages{
        stage('Setup'){
            steps {
                echo "Installing dependencies..."
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test'){
            steps {
                echo "Running unit tests..."
                sh '''
                    . venv/bin/activate
                    pytest --maxfail=1 --disable-warnings -q
                '''
            }
        }

        stage('Build Docker Image'){
            steps {
                echo "Building Docker image ${IMAGE_NAME}:${params.DEPLOY_ENV}"
                sh "docker build -t ${IMAGE_NAME}:${params.DEPLOY_ENV} ."
            }
        }

        stage('Deploy'){
            steps {
                echo "Deploying container for environment: ${params.DEPLOY_ENV}"
                sh '''
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} -p 5000:5000 \
                        -e APP_NAME="${APP_NAME}" \
                        -e DEPLOY_ENV="${params.DEPLOY_ENV}" \
                        ${IMAGE_NAME}:${params.DEPLOY_ENV}
                '''
            }
        }
    }

    post {
        always{
            echo "Cleaning up virtual environment..."
            sh 'rm -rf venv'
        }
        success{
            echo "Build and deploy successful! Visit http://localhost:5000"
        }
        failure{
            echo "Pipeline failed."
        }
    }
}
