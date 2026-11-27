"""
=== A04: OPERACIONES ARITMÉTICAS ===

Contexto: Banco de pruebas de resistencias.

Tu misión (requerimientos técnicos):
Calcula corriente y potencia a partir de voltaje y resistencia.
"""

voltaje = 12.0
resistencia = 100.0
if resistencia > 0:
    corriente = voltaje / resistencia
    potencia = voltaje * corriente
    print(f"I = {corriente:.3f} A | P = {potencia:.2f} W")
else:
    print("Resistencia inválida")
