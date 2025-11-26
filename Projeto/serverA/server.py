from flask import Flask, request, jsonify
import numpy as np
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
        print("Servidor A: conectado ao broker MQTT")
        break
    except Exception:
        print("Servidor A: broker não pronto, tentando novamente em 2s...")
        time.sleep(2)

@app.route("/process-numbers", methods=["POST"])
def process_numbers():
    data = request.get_json()
    if "numbers" not in data:
        return jsonify({"error": "Missing 'numbers' field"}), 400
    numbers = data["numbers"]
    arr = np.array(numbers)
    result = {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "std_dev": float(np.std(arr)),
    }

    client.publish("resultado/numbers", json.dumps(result))

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
