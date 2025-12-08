from src.core.validators import validate_positive, ValidationError

class InsuranceCalculator:
    """
    Calculadora general de seguros (auto, vida, hogar).
    Aplica principios SOLID.
    """

    def calculate(self, insurance_type: str, amount: float) -> float:
        validate_positive(amount, "amount")

        insurance_type = insurance_type.lower()

        if insurance_type == "auto":
            return self._calculate_auto(amount)

        elif insurance_type == "vida":
            return self._calculate_life(amount)

        elif insurance_type == "hogar":
            return self._calculate_home(amount)

        else:
            raise ValidationError("Tipo de seguro no válido. Use: auto, vida u hogar.")

    def _calculate_auto(self, amount: float) -> float:
        # Ejemplo: 5% del valor del vehículo
        return amount * 0.05

    def _calculate_life(self, amount: float) -> float:
        # Ejemplo: 2% del monto asegurado
        return amount * 0.02

    def _calculate_home(self, amount: float) -> float:
        # Ejemplo: 3% del valor de la vivienda
        return amount * 0.03

