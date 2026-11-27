"""
=== A29: SECUENCIADOR HAIL MARY ===

Contexto: Ocho indicadores deben activarse de forma cíclica.

Tu misión (requerimientos técnicos):
Implementa rotación circular de un registro de ocho bits.
"""

registro = 0b10000001
for _ in range(8):
    print(f"{registro:08b}")
    registro = ((registro << 1) | (registro >> 7)) & 0xFF
