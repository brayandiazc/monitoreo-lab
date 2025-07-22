from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Métricas personalizadas
REQUEST_COUNT = Counter('app_requests_total', 'Total de peticiones', ['endpoint'])
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Latencia de peticiones', ['endpoint'])

@app.route('/')
def hello():
    REQUEST_COUNT.labels(endpoint='/').inc()
    with REQUEST_LATENCY.labels(endpoint='/').time():
        return jsonify({"message": "Hola desde la app monitoreada 🚀"})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
