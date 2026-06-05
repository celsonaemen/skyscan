from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)  # Libera CORS pra qualquer origem

@app.route('/flights')
def get_flights():
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    # Raio de busca (aproximadamente 150km)
    delta = 1.35
    lamin = lat - delta
    lamax = lat + delta
    lomin = lon - delta
    lomax = lon + delta
    
    url = f"https://opensky-network.org/api/states/all?lamin={lamin}&lamax={lamax}&lomin={lomin}&lomax={lomax}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e), "states": []}), 500

@app.route('/health')
def health():
    return jsonify({"status": "online"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
