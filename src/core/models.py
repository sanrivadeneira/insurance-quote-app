from .validators import validate_positive

class InsuranceQuote:
    def __init__(self, base_price):
        validate_positive(base_price, "base_price")
        self.base_price = base_price

    def calculate(self):
        raise NotImplementedError("Implementar en subclase.")


class AutoInsuranceQuote(InsuranceQuote):
    def __init__(self, base_price, vehicle_age):
        super().__init__(base_price)
        validate_positive(vehicle_age, "vehicle_age")
        self.vehicle_age = vehicle_age

    def calculate(self):
        # Fórmula: precio base + depreciación por edad del vehículo
        return self.base_price + (self.vehicle_age * 15)


class LifeInsuranceQuote(InsuranceQuote):
    def __init__(self, base_price, age):
        super().__init__(base_price)
        validate_positive(age, "age")
        self.age = age

    def calculate(self):
        return self.base_price + (self.age * 10)


class HomeInsuranceQuote(InsuranceQuote):
    def __init__(self, base_price, home_value):
        super().__init__(base_price)
        validate_positive(home_value, "home_value")
        self.home_value = home_value

    def calculate(self):
        return self.base_price + (self.home_value * 0.02)
