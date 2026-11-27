"""
=== A22: OPERADORES BITWISE ===

Contexto: Introducción a registros simulados de ocho bits.

Tu misión (requerimientos técnicos):
Demuestra AND, OR, XOR, NOT y desplazamientos.
"""

a, b = 0b10101100, 0b00111100
for nombre, resultado in [("AND", a & b), ("OR", a | b), ("XOR", a ^ b),
                          ("NOT", ~a & 0xFF), ("LSHIFT", (a << 1) & 0xFF), ("RSHIFT", a >> 1)]:
    print(f"{nombre:7} {resultado:08b} 0x{resultado:02X}")
