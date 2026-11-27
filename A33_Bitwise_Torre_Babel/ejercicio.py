"""
=== A33: TORRE DE BABEL ===

Contexto: Dos dispositivos virtuales usan diferente orden de bytes.

Tu misión (requerimientos técnicos):
Intercambia los bytes de una palabra de 16 bits.
"""

palabra = 0x12AB
intercambiada = ((palabra & 0xFF) << 8) | ((palabra >> 8) & 0xFF)
print(f"0x{palabra:04X} -> 0x{intercambiada:04X}")
print("Big endian:", palabra.to_bytes(2, "big").hex(" "))
print("Little endian:", palabra.to_bytes(2, "little").hex(" "))
