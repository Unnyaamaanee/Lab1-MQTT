import paho.mqtt.client as mqtt
import json
import uuid
import time

# === CONFIG ===
BROKER = "161.200.92.6"     # เปลี่ยนได้ตามที่อาจารย์ประกาศ
PORT = 27004
GROUP_NAME = "lamineyala"             # แก้เป็นชื่อกลุ่มของเธอ
TOPIC = f"IotMsgPlatformPartOne/{GROUP_NAME}"

# === MAC ADDRESS ===
MAC_ADDRESS = "62:4f:69:9e:f6:67"  # แก้เป็นของเครื่องจริง

# === CALLBACKS ===
def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)
    payload = json.dumps({"mac_address": MAC_ADDRESS})
    print(f"Publishing to topic: {TOPIC}")
    client.publish(TOPIC, payload)
    print("Message published:", payload)

def on_message(client, userdata, msg):
    print("Received response on:", msg.topic)
    print("Payload:", msg.payload.decode())

# === MAIN ===
client = mqtt.Client(client_id=f"pub-{uuid.uuid4()}")
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.subscribe("IotMsgPlatformPartOne/respond")

client.loop_start()
time.sleep(10)
client.loop_stop()
client.disconnect()
