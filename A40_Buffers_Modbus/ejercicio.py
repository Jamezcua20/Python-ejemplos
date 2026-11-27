"""
=== A40: PARSER DE PALABRAS MODBUS SIMULADO ===

Contexto: Cuatro palabras de 16 bits deben modificarse sin alterar las demás.

Tu misión (requerimientos técnicos):
Lee la primera palabra, modifica solamente el byte alto de la última y reporta todas las palabras.
"""

import struct

def process_stream(paquete):
    if len(paquete) != 8:
        raise ValueError("Se requieren cuatro palabras")
    vista = memoryview(paquete)
    primera = struct.unpack_from(">H", vista, 0)[0]
    vista[6] = (vista[6] + 0x11) & 0xFF
    vista.release()
    return primera

paquete = bytearray.fromhex("11 AA 22 BB 33 CC 44 DD")
print(f"Primera: 0x{process_stream(paquete):04X}")
print([f"0x{x:04X}" for x in struct.unpack(">4H", paquete)])
assert paquete[-2:] == bytes.fromhex("55 DD")
