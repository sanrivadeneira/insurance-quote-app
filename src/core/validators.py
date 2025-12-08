class ValidationError(Exception):
    """Error de validación en el dominio."""
    pass


def validate_positive(value, field_name):
    if value is None:
        raise ValidationError(f"{field_name} no puede ser None.")
    if not isinstance(value, (int, float)):
        raise ValidationError(f"{field_name} debe ser un número.")
    if value < 0:
        raise ValidationError(f"{field_name} no puede ser negativo.")
