import os
from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def home():
    auth = request.authorization

    username = os.environ.get('APP_USERNAME')
    password = os.environ.get('APP_PASSWORD')

    if not auth or auth.username != username or auth.password != password:
        return Response(
            'Login required',
            401,
            {'WWW-Authenticate': 'Basic realm="Login Required"'}
        )

    return 'Welcome! You are successfully authenticated.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
