from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    # os.getenv(key, default) - if APP_NAME is not found, default is used. 
    # APP_NAME is all uppercase because it's conventional to use uppercase for environment variables.
    app_name = os.getenv("APP_NAME", "Python Jenkins Practice")
    deploy_env = os.getenv("DEPLOY_ENV", "development")
    return jsonify({"message": f"Welcome to {app.name}!", "environment": deploy_env})

@app.route('/status')
def status():
    return jsonify({
        "status": "OK",
        "service": "Python Jenkins Practice",
        "version": "1.0.0"
    }), 200

@app.route('/add')
def add():
    try:
        a = float(request.args.get('a',0)) # check the URL query string after ? for a parameter names 'a'
        b = float(request.args.get('b',0)) # if no query, default value is zero
        return jsonify({"operation": "add", "a": a, "b": b, "result": a + b})
    except ValueError:
        return jsonify({"error": "Invalid input"}), 400

@app.route('/multiply')
def multiply():
    try:
        a = float(request.args.get('a',0))
        b = float(request.args.get('b',0))
        return jsonify({"operation": "multiply", "a": a, "b": b, "result": a*b})
    except ValueError:
        return jsonify({"error": "Invalid input"}), 400

@app.route('/info/<name>')
def info(name):
    app_name = os.getenv("APP_NAME", "Python Jenkins Practice")
    return jsonify({"message": f"Hello {name.capitalize()}!", "app": app_name})

# make sure to set host='0.0.0.0' even if we are just running this on localhost. 
# Because docker creates a virtual, isolated network interface in side the container
# setting host='0.0.0.0' would tell Flask app to list on all interfaces within the container.
@if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


