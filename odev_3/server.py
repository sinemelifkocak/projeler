import zmq
import json

# JSON veri dosyası
DATA_FILE = "sensor_data.json"

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")

print("Sunucu çalışıyor...")

while True:
    msg = socket.recv_json()
    print("Gelen istek:", msg)

    data = load_data()
    sensors = data["sensors"]

    if msg["command"] == "search":
        sensor_id = msg["id"]
        result = next((s for s in sensors if s["id"] == sensor_id), None)
        socket.send_json({"result": result})

    elif msg["command"] == "add":
        new_sensor = msg["sensor"]
        sensors.append(new_sensor)
        save_data(data)
        socket.send_json({"result": "Sensor eklendi"})

    elif msg["command"] == "activate":
        sensor_id = msg["id"]
        for s in sensors:
            if s["id"] == sensor_id:
                s["status"] = "active"
        save_data(data)
        socket.send_json({"result": "Sensor aktif edildi"})

    elif msg["command"] == "deactivate":
        sensor_id = msg["id"]
        for s in sensors:
            if s["id"] == sensor_id:
                s["status"] = "inactive"
        save_data(data)
        socket.send_json({"result": "Sensor pasif edildi"})

    else:
        socket.send_json({"error": "Bilinmeyen komut"})
