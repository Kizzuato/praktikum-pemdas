from flask import Flask, request, jsonify
import os
import json

filePath = 'data.json'
app = Flask(__name__)


def load_messages():
    """Load messages list from the JSON file. Returns empty list if file missing or invalid."""
    if not os.path.exists(filePath):
        return []
    try:
        with open(filePath, 'r', encoding='utf-8') as f:
            return json.load(f) or []
    except (json.JSONDecodeError, OSError):
        return []


def save_messages(messages):
    """Save messages list to the JSON file (pretty-printed)."""
    with open(filePath, 'w', encoding='utf-8') as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)


@app.route('/api', methods=['GET'])
def get_messages():
    messages = load_messages()
    return jsonify(messages)


@app.route('/api', methods=['POST'])
def add_message():
    data = request.get_json() or {}
    temperature = data.get('temperature')
    humidity = data.get('humidity')
    if temperature and humidity is None:
        return jsonify({'error': 'Missing "text" field'}), 400

    messages = load_messages()
    new_message = {
        'temperature': temperature,
        'humidity': humidity
    }
    messages.append(new_message)
    save_messages(messages)
    return jsonify(new_message), 201


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0")