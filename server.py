from flask import Flask, request, jsonify, send_from_directory
import requests
import os

app = Flask(__name__, static_folder='static')

API_KEY = os.environ.get('ANTHROPIC_API_KEY', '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')

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api', methods=['POST'])
def proxy():
    try:
        body = request.get_json()
        resp = requests.post(
            'https://api.anthropic.com/v1/messages',
            json=body,
            headers={
                'x-api-key': API_KEY,
                'anthropic-version': '2023-06-01',
                'Content-Type': 'application/json'
            },
            timeout=120
        )
        return jsonify(resp.json()), resp.status_code
    except Exception as e:
        return jsonify({'error': {'type': 'server_error', 'message': str(e)}}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8765))
    print(f'Servidor rodando na porta {port}')
    app.run(host='0.0.0.0', port=port)
