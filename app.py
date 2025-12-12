from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import requests
import os

app = Flask(__name__, static_folder='.')
CORS(app)

API_KEY = ""
BASE_URL = "https://api.predict.fun/v1/markets"

@app.route('/')
def index():
    return send_from_directory('.', 'predict_fun_markets.html')

@app.route('/api/markets')
def get_markets():
    first = request.args.get('first', '150')
    after = request.args.get('after', None)
    
    headers = {
        'x-api-key': API_KEY
    }
    
    params = {
        'first': first
    }
    
    if after:
        params['after'] = after
    
    try:
        response = requests.get(BASE_URL, headers=headers, params=params)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/markets/<int:market_id>/orderbook')
def get_orderbook(market_id):
    headers = {
        'x-api-key': API_KEY
    }
    
    url = f"{BASE_URL}/{market_id}/orderbook"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 启动 Predict.fun Markets 服务器...")
    print("📍 访问地址: http://localhost:5000")
    print()
    app.run(host='0.0.0.0', port=5000, debug=True)

