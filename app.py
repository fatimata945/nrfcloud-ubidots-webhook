from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

UBIDOTS_TOKEN = os.environ.get("UBIDOTS_TOKEN")
UBIDOTS_DEVICE_LABEL = os.environ.get("UBIDOTS_DEVICE_LABEL")

@app.route("/nrfcloud", methods=["POST"])
def nrfcloud():
    data = request.get_json()
    print("NRF CLOUD PAYLOAD:", data)

    if not UBIDOTS_TOKEN or not UBIDOTS_DEVICE_LABEL:
        return jsonify({"error": "Ubidots env vars not set"}), 500

    url = f"https://industrial.api.ubidots.com/api/v1.6/devices/{UBIDOTS_DEVICE_LABEL}/"
    headers = {
        "X-Auth-Token": UBIDOTS_TOKEN,
        "Content-Type": "application/json"
    }

    payload = {
        "temperature": 25,
        "humidity": 50
    }

    r = requests.post(url, json=payload, headers=headers)
    return jsonify({"ubidots_status": r.status_code}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
