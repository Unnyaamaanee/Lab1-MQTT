import paho.mqtt.client as mqtt
import uuid

BROKER = "161.200.92.6"     # เปลี่ยนได้ตามที่อาจารย์ประกาศ
PORT = 27004
TOPIC = "IotMsgPlatformPartOne/respond"

def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print(f"Received message on topic: {msg.topic}")
    print("Payload:", msg.payload.decode())

client = mqtt.Client(client_id=f"sub-{uuid.uuid4()}")
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
