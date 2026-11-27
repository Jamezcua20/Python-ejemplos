"""
=== A28: TELEMETRÍA HAIL MARY ===

Contexto: Un byte contiene dos campos de telemetría.

Tu misión (requerimientos técnicos):
Empaqueta dos valores de cuatro bits y recupéralos.
"""

energia, temperatura = 9, 12
assert 0 <= energia <= 15 and 0 <= temperatura <= 15
dato = (energia << 4) | temperatura
print(f"Trama: 0x{dato:02X}")
print("Campos:", (dato >> 4) & 15, dato & 15)
