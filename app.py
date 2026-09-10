from flask import Flask, render_template, request, jsonify, send_from_directory
from chatbot import rule_based_chatbot
import os

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_input = data.get('message', '')
    response = rule_based_chatbot(user_input)
    return jsonify({'response': response})

@app.route('/<path:path>')
def static_proxy(path):
    # Serve static files (JS, CSS)
    return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(debug=True) 