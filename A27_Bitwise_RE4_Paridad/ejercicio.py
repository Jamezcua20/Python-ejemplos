"""
=== A27: PARIDAD IMPAR ===

Contexto: Un dispositivo ficticio comprueba integridad de un byte.

Tu misión (requerimientos técnicos):
Verifica paridad impar de ocho bits; modifica los campos y recalcula el bit cero.
"""

registro = 0xCE
if registro.bit_count() % 2 != 1:
    print("Error de paridad")
else:
    print("Paridad correcta")
    mutacion = (registro >> 6) & 0b11
    print("Nivel:", mutacion)
    registro &= ~((0b11 << 6) | (1 << 1) | 1)
    registro |= 1 ^ (registro.bit_count() & 1)
    print(f"Registro final: 0x{registro:02X}")
    assert registro.bit_count() % 2 == 1
