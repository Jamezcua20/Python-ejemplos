"""
=== A39: DECODIFICACIÓN BINARIA ===

Contexto: Un dispositivo transmite dos medidas de 16 bits.

Tu misión (requerimientos técnicos):
Usa struct para decodificar bytes en big-endian.
"""

import struct
trama = bytes.fromhex("12 34 00 64")
sensor, valor = struct.unpack(">HH", trama)
print(f"Sensor: 0x{sensor:04X}; valor: {valor}")
