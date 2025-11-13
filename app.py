from flask import Flask, render_template
from flask_socketio import SocketIO
from kafka import KafkaProducer, KafkaConsumer
import json
import os
import threading

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)
@app.route('/') 
def index(): 
    return render_template('index.html')

def consume_messages():
    consumer = KafkaConsumer(
        'chat',
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
    for message in consumer:
        data = message.value
        socketio.emit("incoming_message", data)

threading.Thread(target=consume_messages, daemon=True).start()

@socketio.on("outgoing_message")
def handle_outgoing_message(data):
    username = data.get("user", "Anonymous")   # default fallback
    text = data.get("text", "")

    message = {
        "user": username,
        "text": text
    }

    # Send to Kafka
    producer.send("chat", message)
    producer.flush()

    print(f"📥 Received outgoing.message: {message}")

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
