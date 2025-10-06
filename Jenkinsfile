pipeline {
    agent any  // Run on any agent/node
    
    // we can define variables available throughout the pipeline using environment {}
    // stages are a group of many stage - each stage is a logical division of work. (Build, Test, Deploy)
    // steps contains the actual commands or actions to execute.

    // we can set custom variables with parameters {} and call by params.name.
    // Useful Built-in variables: env and currentBuild
    // env.BUILD_NUMBER, env.BRANCH_NAME(git branch name), env.WORKSPACE(path to the workspace)
    // currentBUILD.result(SUCCESS, FAILURE), currentBUILD.displayName(Build display name)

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
    
    // We can also use 'always' and 'cleanup' 
    // 'always' runs regardless fo the status and 'cleanup' executes at the end of tasks.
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