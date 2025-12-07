# insurance-quote-app
Cotizador Seguros

Insurance Quote App – Proyecto Académico
Descripción

Aplicación para cotizar diferentes tipos de seguros (auto, vida, hogar), enfocada en la separación de responsabilidades y la aplicación de principios SOLID.
Este repositorio incluye el módulo Core, responsable de la lógica de negocio, y será la base para futuras capas como API REST, interfaz web o base de datos.

git clone https://github.com/sanrivadeneira/insurance-quote-app.git
cd insurance-quote-app
pip install -r requirements.txt


# src/core/validators.py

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
