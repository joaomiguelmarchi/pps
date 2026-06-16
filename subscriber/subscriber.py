import paho.mqtt.client as mqtt

BROKER = "mqtt-broker"
TOPIC = "hello/topic"

def on_message(client, userdata, message):
    print(f"Recebido: {message.payload.decode()}")

client = mqtt.Client()
client.on_message = on_message

client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)

print("Aguardando mensagens...")

client.loop_forever()
