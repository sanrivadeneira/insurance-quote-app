from .models import AutoInsuranceQuote, LifeInsuranceQuote, HomeInsuranceQuote

def calculate_insurance(data):
    insurance_type = data.get("type")

    if insurance_type == "auto":
        quote = AutoInsuranceQuote(
            base_price=data["base_price"],
            vehicle_age=data["vehicle_age"]
        )
    elif insurance_type == "life":
        quote = LifeInsuranceQuote(
            base_price=data["base_price"],
            age=data["age"]
        )
    elif insurance_type == "home":
        quote = HomeInsuranceQuote(
            base_price=data["base_price"],
            home_value=data["home_value"]
        )
    else:
        raise ValueError("Tipo de seguro no válido.")

    return {"total": quote.calculate()}

