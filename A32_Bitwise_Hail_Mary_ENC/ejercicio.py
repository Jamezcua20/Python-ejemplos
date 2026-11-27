"""
=== A32: CODIFICACIÓN XOR ===

Contexto: Canal de telemetría simulado de la Hail Mary.

Tu misión (requerimientos técnicos):
Aplica XOR con una máscara y recupera el byte original.
"""

dato, mascara = 0xA7, 0x5C
codificado = dato ^ mascara
recuperado = codificado ^ mascara
print(f"0x{dato:02X} -> 0x{codificado:02X} -> 0x{recuperado:02X}")
assert recuperado == dato
