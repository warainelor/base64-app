from flask import Flask, render_template, request, jsonify
import base64

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encode', methods=['POST'])
def encode():
    try:
        text = request.json['text']
        encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
        return jsonify({'result': encoded})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/decode', methods=['POST'])
def decode():
    try:
        encoded_text = request.json['text']
        decoded = base64.b64decode(encoded_text).decode('utf-8')
        return jsonify({'result': decoded})
    except Exception as e:
        return jsonify({'error': 'Invalid base64 string'}), 400

if __name__ == '__main__':
    import os
    from dotenv import load_dotenv
    
    # Load environment variables from .env file
    load_dotenv()
    
    # Get configuration from environment variables with defaults
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 3000))
    
    app.run(debug=debug, host=host, port=port)