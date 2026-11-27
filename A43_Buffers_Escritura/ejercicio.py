"""
=== A43: ESCRITURA BINARIA ===

Contexto: Un registro virtual contiene dos palabras de 16 bits.

Tu misión (requerimientos técnicos):
Modifica la segunda palabra directamente en un bytearray.
"""

import struct
buffer = bytearray(4)
struct.pack_into(">H", buffer, 0, 0x1234)
struct.pack_into(">H", buffer, 2, 0xABCD)
print(buffer.hex(" "))
assert struct.unpack(">2H", buffer) == (0x1234, 0xABCD)
