from flask import Flask, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)

allowed_origin = os.getenv("ALLOWED_ORIGIN", "*")
CORS(app, resources={r"/*": {"origins": allowed_origin}})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "willexos-cloud"
    })

@app.route("/gate/status", methods=["GET"])
def gate_status():
    return jsonify({
        "site": "demo-site",
        "gate": "closed",
        "online": True
    })

@app.route("/gate/open", methods=["POST"])
def gate_open():
    data = request.get_json(silent=True) or {}
    return jsonify({
        "success": True,
        "message": "Open command accepted",
        "payload": data
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)