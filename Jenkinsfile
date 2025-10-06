pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Setting up workspace...'
                sh 'pwd'
                sh 'ls -la'
            }
        }
        
        stage('Verify Scripts') {
            steps {
                echo 'Checking if scripts exist and are executable...'
                // -f for file, -d for directory (even if we don't use -d here)
                // exit code for successful operation is 0. 1-255 is code for failure.
                // you can check the exit code with 'if [ $? -eq 0 ]'
                sh '''
                    cd scripts
                    if [ -f calculator.sh ]; then
                        echo "calculator.sh found"
                        chmod +x calculator.sh
                    else
                        echo "calculator.sh not found"
                        exit 1
                    fi
                    
                    if [ -f test_calculator.sh ]; then
                        echo "test_calculator.sh found"
                        chmod +x test_calculator.sh
                    else
                        echo "test_calculator.sh not found"
                        exit 1
                    fi
                '''
            }
        }
        
        stage('Run Tests') {
            steps {
                echo 'Running calculator tests...'
                sh 'cd scripts && ./test_calculator.sh'
            }
        }
        
        stage('Execute Application') {
            steps {
                echo 'Running the calculator application...'
                sh 'cd scripts && ./calculator.sh'
            }
        }
        
        stage('Deploy') {
            steps {
                echo 'Deploying calculator script...'
                sh '''
                    mkdir -p deploy
                    cp scripts/calculator.sh deploy/
                    echo "Script deployed to deploy/ directory"
                    ls -l deploy/
                '''
            }
        }
    }
    
    post {
        success {
            echo 'Pipeline completed successfully!'
            echo 'All tests passed and application deployed.'
        }
        failure {
            echo 'Pipeline failed!'
            echo 'Check the console output for errors.'
        }
    }
}