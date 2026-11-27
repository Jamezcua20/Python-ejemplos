"""
=== A23: MÁSCARAS BÁSICAS ===

Contexto: Simulación de un registro de control.

Tu misión (requerimientos técnicos):
Enciende bit 3, alterna bit 0 dos veces, lee y limpia bit 5.
"""

registro = 0
registro |= 1 << 3
print(f"OR: {registro:08b}")
for _ in range(2):
    registro ^= 1 << 0
    print(f"XOR: {registro:08b}")
registro |= 1 << 5
print("Bit 5 activo:", bool(registro & (1 << 5)))
registro &= ~(1 << 5)
print(f"Final: {registro:08b}")
