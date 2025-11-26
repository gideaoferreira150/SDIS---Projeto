import threading
import time
import requests
import json
import paho.mqtt.client as mqtt

BROKER = "mosquitto-broker"
PORT = 1883
TOPIC = "resultados"

resultados = {
    "servidor_a": None,
    "servidor_b": None
}

def chamar_servidor_a():
    global resultados
    try:
        numeros = [10, 20, 30, 40, 50] 
        response = requests.post("http://servidor-a:5001/process-numbers", json={"numbers": numeros})
        resultados["servidor_a"] = response.json()
        print(f"[Cliente] Resultado do Servidor A: {resultados['servidor_a']}")
        client_mqtt.publish(TOPIC, json.dumps({"servidor_a": resultados["servidor_a"]}))
    except Exception as e:
        print(f"[Cliente] Erro ao chamar Servidor A: {e}")

def chamar_servidor_b():
    global resultados
    try:
        texto = "hello mensageria distribuida world"
        response = requests.post("http://servidor-b:5002/analyze-text", json={"text": texto})
        resultados["servidor_b"] = response.json()
        print(f"[Cliente] Resultado do Servidor B: {resultados['servidor_b']}")
        client_mqtt.publish(TOPIC, json.dumps({"servidor_b": resultados["servidor_b"]}))
    except Exception as e:
        print(f"[Cliente] Erro ao chamar Servidor B: {e}")

client_mqtt = mqtt.Client()
client_mqtt.connect(BROKER, PORT, 60)
client_mqtt.loop_start()

thread_a = threading.Thread(target=chamar_servidor_a)
thread_b = threading.Thread(target=chamar_servidor_b)

thread_a.start()
thread_b.start()

for i in range(5):
    print(f"[Cliente] Fazendo outra tarefa... {i}")
    time.sleep(1)

thread_a.join()
thread_b.join()

print("\n--- RESULTADOS FINAIS ---")
print(f"Servidor A: {resultados['servidor_a']}")
print(f"Servidor B: {resultados['servidor_b']}")

client_mqtt.loop_stop()
client_mqtt.disconnect()
