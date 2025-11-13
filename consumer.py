# # consumer.py
# import json
# import os
# from kafka import KafkaConsumer
# from flask_socketio import SocketIO
# from flask import Flask

# KAFKA_BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP', 'kafka:9092')
# TOPIC = os.getenv('KAFKA_TOPIC', 'chat-messages')

# # We'll use a minimal SocketIO client to emit messages back into Flask-SocketIO server.
# # One approach: run the consumer inside the same Flask app process (one or more worker pods).
# # Alternatively run as separate process and connect to the Flask-SocketIO server via Redis pub/sub or by HTTP.
# # For simplicity here, we run the consumer and emit to the same server instance via SocketIO's message queue.
# app = Flask(__name__)
# socketio = SocketIO(app, message_queue=os.getenv('SOCKETIO_MESSAGE_QUEUE'))  # e.g. redis://redis:6379/0

# def start_consumer():
#     consumer = KafkaConsumer(
#         TOPIC,
#         bootstrap_servers=KAFKA_BOOTSTRAP,
#         value_deserializer=lambda v: json.loads(v.decode('utf-8')),
#         auto_offset_reset='earliest',
#         enable_auto_commit=True,
#         group_id='chat-consumers'
#     )
#     for msg in consumer:
#         payload = msg.value
#         socketio.emit('chat.message', payload, broadcast=True)

# if __name__ == "__main__":
#     start_consumer()
