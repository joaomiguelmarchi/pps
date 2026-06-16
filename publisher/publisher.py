import paho.mqtt.client as mqtt
import time

BROKER = "mqtt-broker"
TOPIC = "hello/topic"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

while True:
    msg = "Hello World MQTT 🚀"
    client.publish(TOPIC, msg)
    print(f"Enviado: {msg}")
    time.sleep(3)
