from flask import request, jsonify
from src.core.security.rate_limiter import rate_limiter
from src.core.insurance.insurance_calculator import InsuranceCalculator

def register_routes(app):

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"}), 200

    @app.route("/quote", methods=["POST"])
    def quote():
        ip = request.remote_addr

        # Protección contra fuerza bruta
        if not rate_limiter.is_allowed(ip):
            return jsonify({"error": "Too many requests"}), 429

        data = request.get_json()
        insurance_type = data.get("insurance_type")
        amount = data.get("amount")

        calculator = InsuranceCalculator()
        quote_value = calculator.calculate(insurance_type, amount)

        return jsonify({
            "insurance_type": insurance_type,
            "amount": amount,
            "quote": quote_value
        }), 200

