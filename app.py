from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "container_environment": os.environ.get('ENV', 'production'),
        "message": "Deterministic system check passed."
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)