import logging
import subprocess
import random

from flask import Flask, request, jsonify

app = Flask(__name__)

LEBANESE_CITIES = [
    'Beirut', 'Tripoli', 'Sidon', 'Tyre', 'Byblos', 'Nabatieh', 'Jounieh'
]

@app.route('/')
def hello():
    """Return a friendly HTTP greeting."""
    return 'Hello World'

@app.route('/random_cities')
def random_cities():
    """Return a random Lebanese city."""
    city = random.choice(LEBANESE_CITIES)
    return jsonify({'city': city})

@app.route('/unsafe')
def unsafe():
    """Demonstrate a command injection vulnerability."""
    cmd = request.args.get('cmd', 'echo hello')
    # B602: subprocess call with shell=True identified, security issue.
    subprocess.call(cmd, shell=True)
    return 'Command executed'

@app.errorhandler(500)
def server_error(e):
    logging.exception('An error occurred during a request.')
    return """
    An internal error occurred: <pre>{}</pre>
    See logs for full stacktrace.
    """.format(e), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
