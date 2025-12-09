from flask import Flask, jsonify
import logging
import time
import random
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

REQUESTS = Counter(
    'flask_requests_total',
    'Número total de peticiones',
    ['endpoint']
)

@app.route('/')
def home():
    REQUESTS.labels(endpoint='/').inc()
    app.logger.info('Home endpoint accessed')
    return jsonify(message='Flask DevOps Project OK')

@app.route('/health')
def health():
    return jsonify(status='healthy'), 200

@app.route('/work')
def work():
    REQUESTS.labels(endpoint='/work').inc()
    time.sleep(random.uniform(0.1, 0.5))
    app.logger.info('Work endpoint executed')
    return jsonify(status='done')

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)