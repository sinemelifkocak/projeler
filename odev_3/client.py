import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

def send(command):
    socket.send_json(command)
    reply = socket.recv_json()
    print("Sunucu cevabı:", reply)

print("\nKomutlar:")
print("1 - Sensor Ara")
print("2 - Sensor Ekle")
print("3 - Sensoru Aktif Et")
print("4 - Sensoru Pasif Et\n")

secim = input("Seçim: ")

if secim == "1":
    sensor_id = int(input("Sensor ID: "))
    send({"command": "search", "id": sensor_id})

elif secim == "2":
    id = int(input("ID: "))
    type = input("Tür: ")
    value = input("Değer: ")
    send({
        "command": "add",
        "sensor": {"id": id, "type": type, "status": "active", "value": value}
    })

elif secim == "3":
    sensor_id = int(input("Aktif edilecek sensor ID: "))
    send({"command": "activate", "id": sensor_id})

elif secim == "4":
    sensor_id = int(input("Pasif edilecek sensor ID: "))
    send({"command": "deactivate", "id": sensor_id})

else:
    print("Geçersiz")
