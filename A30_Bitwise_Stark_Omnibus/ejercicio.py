"""
=== A30: STARK OMNIBUS ===

Contexto: Un registro de 16 bits integra identificador y estado.

Tu misión (requerimientos técnicos):
Construye y extrae campos de 4, 8 y 4 bits.
"""

id_dispositivo, valor, flags = 3, 175, 5
trama = (id_dispositivo << 12) | (valor << 4) | flags
print(f"Trama: 0x{trama:04X}")
print((trama >> 12) & 15, (trama >> 4) & 255, trama & 15)
