from flask import request, jsonify
import os

API_KEY = os.getenv("API_KEY", "12345")  # valor por defecto

def require_api_key():
    key = request.headers.get("x-api-key")

    if key != API_KEY:
        return jsonify({"error": "Unauthorized: Invalid API key"}), 401

