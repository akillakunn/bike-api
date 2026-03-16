from flask import Flask, jsonify

app = Flask(__name__)

bikes = {
    "yamaha": {"model": "Yamaha R6", "top_speed": "160 mph"},
    "kawasaki": {"model": "Kawasaki Ninja ZX-6R", "top_speed": "164 mph"},
    "bmw": {"model": "BMW S1000RR", "top_speed": "188 mph"}
}

@app.route("/")
def home():
    return "Cloud API is running"

@app.route("/bike/<brand>")
def get_bike(brand):
    if brand in bikes:
        return jsonify(bikes[brand]), 200
    else:
        return jsonify({"error": "Bike not found"}), 404

@app.route("/bikes")
def all_bikes():
    return jsonify(bikes), 200

@app.route("/health")
def health():
    return jsonify({"status": "API running"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)