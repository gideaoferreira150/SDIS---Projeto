from flask import Flask, request, jsonify
from collections import Counter
import time
import paho.mqtt.client as mqtt
import json

BROKER = "mosquitto-broker"
PORT = 1883

app = Flask(__name__)

client = mqtt.Client()
while True:
    try:
        client.connect(BROKER, PORT, 60)
        print("Servidor B: conectado ao broker MQTT")
        break
    except Exception:
        print("Servidor B: broker não pronto, tentando novamente em 2s...")
        time.sleep(2)

@app.route("/analyze-text", methods=["POST"])
def analyze_text():
    data = request.get_json()
    if "text" not in data:
        return jsonify({"error": "Missing 'text' field"}), 400
    words = data["text"].split()
    counter = Counter(words)
    result = dict(counter.most_common(5))

    client.publish("resultado/text", json.dumps(result))

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
