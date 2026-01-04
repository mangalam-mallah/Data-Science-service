from flask import Flask
from flask import request,jsonify
from .service.messageService import MessageService
from kafka import KafkaProducer
import json
import os
import time

app = Flask(__name__)
app.config.from_pyfile('config.py')

messageService = MessageService()
kafka_host = os.getenv('KAFKA_HOST', 'kafka')
kafka_port = os.getenv('KAFKA_PORT', '9092')
kafka_bootstrap_servers = f"{kafka_host}:{kafka_port}"
#kafka_bootstrap_servers = "localhost:29092"


producer = None


def get_producer():
    global producer
    if producer is None:
        for attempt in range(10):
            try:
                producer = KafkaProducer(
                    bootstrap_servers=[kafka_bootstrap_servers],
                    value_serializer=lambda v: json.dumps(v).encode('utf-8')
                )
                print("Kafka producer connected")
                break
            except Exception as e:
                print(f"Kafka not ready, retrying... ({attempt + 1}/10)")
                time.sleep(3)
    return producer 


@app.route('/ds/v1/message', methods=['POST'])
def handle_message():
    raw_user_id = (
        request.headers.get('X-User-Id')
        or request.headers.get('x-user-id')
    )

    if not raw_user_id:
        return jsonify({'error': 'X-User-Id header is required'}), 400

    data = request.get_json(force=True)
    if not data or 'message' not in data:
        return jsonify({'error': 'message field is required'}), 400

    message = data['message']
    if not isinstance(message, str) or not message.strip():
        return jsonify({'error': 'message must be a non-empty string'}), 400

    result = messageService.process_message(message)
    if result is None:
        return jsonify({'error': 'Invalid message format'}), 400

    payload = {
        **result.serialize(),
        "user_id": {"userId": raw_user_id}
    }

    producer = get_producer()
    if producer is None:
        return jsonify({'error': 'Kafka unavailable'}), 503

    try:
        future = producer.send('expense_service', payload)
        future.get(timeout=5)
    except Exception as e:
        return jsonify({'error': 'Failed to enqueue expense'}), 500

    return jsonify(payload), 200




@app.route('/', methods=['GET'])
def handle_get():
    print("Hello World from python environment")
    return jsonify({
        "message": "Hello World from python environment",
        "status": "success"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8010, debug=True)