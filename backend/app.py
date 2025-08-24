from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

locations = []

@app.route("/update_location", methods=["POST"])
def update_location():
    data = request.get_json()
    if "lat" in data and "lon" in data:
        locations.append({"lat": data["lat"], "lon": data["lon"]})
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error", "message": "Invalid data"}), 400

@app.route("/locations", methods=["GET"])
def get_locations():
    if not locations:
        dummy = [
            {"lat": 22.8456, "lon": 89.5403},
            {"lat": 23.8103, "lon": 90.4125},
            {"lat": 24.3636, "lon": 88.6241}
        ]
        return jsonify(dummy)
    return jsonify(locations)

@app.route("/track")
def track():
    return send_from_directory('../frontend', 'index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
