"""
Random Picker Microservice
CS361 - Sprint 3

Endpoints:
    POST /pick     
    GET  /health

Run with:  python picker.py       (listens on http://localhost:5003)
"""

import random

from flask import Flask, jsonify, request

app = Flask(__name__)

PORT = 5003

@app.after_request
def allow_cross_origin(response):
    """Browser frontends run on a different port, so they need these headers.
    Without them the browser blocks the response before the caller sees it."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response
 



@app.route("/pick", methods=["POST"])
def pick():
    body = request.get_json(silent=True) or {}
    options = body.get("options")

    if not isinstance(options, list) or len(options) < 2:
        return jsonify({"error": "'options' must be a list of at least 2 entries."}), 400

    
    history = body.get("history") or []
    pool = [option for option in options if option not in history] or options

    return jsonify({"pick": random.choice(pool), "history_reset": pool is options})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(port=PORT, debug=True)