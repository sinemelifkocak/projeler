from flask import Flask, request, jsonify
import json

app = Flask(__name__)

DATA_FILE = "ucus_log.json"

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

@app.route("/get_flight", methods=["POST"])
def get_flight():
    data = request.json
    flight_id = data.get("id")

    logs = load_data()["flights"]

    for flight in logs:
        if flight["id"] == flight_id:
            return jsonify({"status": "OK", "points": flight["points"]})

    return jsonify({"status": "NOT_FOUND", "message": "Uçuş bulunamadı!"})

if __name__ == "__main__":
    print("Flask sunucu çalışıyor: http://127.0.0.1:5000")
    app.run(debug=True)
