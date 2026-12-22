from paho.mqtt import client as mqtt_client
import paho.mqtt.publish as publish

broker = 'localhost'
port = 1883
topic = "emqx/esp32-1"
# Generate a Client ID with the subscribe prefix.
client_id = "Server"
username = ''
password = ''

def connect_mqtt() -> mqtt_client:
    def on_connect(client, userdata, flags, reason_code, properties):
        if reason_code == 0:
            print("Connected to MQTT Broker!")
            publish.single(topic, "start")
        else:
            print(f"Failed to connect, return code {reason_code}")

    client = mqtt_client.Client( 
        client_id=client_id,
        callback_api_version=mqtt_client.CallbackAPIVersion.VERSION2,
    )
    client.on_connect = on_connect
    client.connect(broker, port)
    return client


def subscribe(client: mqtt_client):
    def on_message(client, userdata, msg):
        msg_string = msg.payload.decode()
        print(f"Received `{msg_string}` from `{msg.topic}` topic")
        if (msg_string != "start"):
            normalise(msg_string)
            publish.single(topic, "start")
    client.subscribe(topic)
    client.on_message = on_message


class Devices:
    mac_address:str
    name:str
    rssi:int
    time:str


    def __init__(self, mac_address, name, rssi, time):
        self.mac_address = mac_address
        self.name = name
        self.rssi = rssi
        self.time = time

    def print(self):
        print(self.mac_address, self.rssi, self.time, self.name)

def normalise(msg):
    if len(msg) > 0 and msg != "start":
        for row in msg.split("; "):
            if row:
                cut = row.split(", ")
                dev = Devices(cut[1],
                              cut[4],
                              int(cut[2]),
                              cut[0])
                if dev.name == "BEACON":
                    dev.print()

def run():
    client = connect_mqtt()
    subscribe(client)
    client.loop_forever()

if __name__ == '__main__':
    run()
