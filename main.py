import logging
import random
import subprocess

from flask import Flask, request, jsonify

app = Flask(__name__)

COOL_CARS = [
    "Porsche 911",
    "Ferrari F40",
    "Lamborghini Countach",
    "Aston Martin DB5",
    "McLaren F1",
    "Jaguar E-Type",
    "Chevrolet Corvette",
    "Ford Mustang",
    "Bugatti Veyron",
    "Dodge Viper"
]

@app.route('/')
def hello():
    """Return a friendly HTTP greeting."""
    return 'Hello World'

@app.route('/unsafe')
def unsafe():
    """Demonstrate a command injection vulnerability."""
    cmd = request.args.get('cmd', 'echo hello')
    # B602: subprocess call with shell=True identified, security issue.
    subprocess.call(cmd, shell=True)
    return 'Command executed'

@app.route('/cool_cars')
def cool_cars():
    """Return a random cool car."""
    car = random.choice(COOL_CARS)
    return jsonify({'car': car})

@app.errorhandler(500)
def server_error(e):
    logging.exception('An error occurred during a request.')
    return """
    An internal error occurred: <pre>{}</pre>
    See logs for full stacktrace.
    """.format(e), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
