"""
=== A34: CROSSOVER DE TELEMETRÍA ===

Contexto: Panel integra datos de varios módulos ficticios.

Tu misión (requerimientos técnicos):
Empaqueta flags y medición, valida paridad y recupera campos.
"""

sensor, flags, medida = 5, 3, 170
trama = (sensor << 13) | (flags << 9) | (medida << 1)
trama |= 1 ^ (trama.bit_count() & 1)
assert trama.bit_count() % 2 == 1
print(f"Trama: 0x{trama:04X}")
print("Sensor, flags, medida:", (trama >> 13) & 7, (trama >> 9) & 15, (trama >> 1) & 255)
