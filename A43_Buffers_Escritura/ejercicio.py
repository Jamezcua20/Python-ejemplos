""" =====================================================================
   BUFFERS: RECALIBRACIÓN DE REGISTROS
   =====================================================================
   Contexto: La terminal de diagnóstico de la Ishimura necesita modificar
   una palabra dentro de un banco de telemetría simulado.

   Tu Misión (Requerimientos Técnicos):
   1. Declara un bytearray de 4 bytes.
   2. Guarda 0x1234 y 0xABCD en big-endian utilizando struct.pack_into().
   3. Modifica únicamente la segunda palabra a 0x55AA.
   4. Imprime el estado inicial y final y verifica que la primera palabra
      no sufrió cambios.
   =====================================================================
"""

import struct

buffer = bytearray(4)
struct.pack_into(">H", buffer, 0, 0x1234)
struct.pack_into(">H", buffer, 2, 0xABCD)
print("Estado inicial:", buffer.hex(" "))

# Offset 2: modificamos la segunda palabra, no los primeros 2 bytes
struct.pack_into(">H", buffer, 2, 0x55AA)
print("Estado final:", buffer.hex(" "))
assert struct.unpack(">2H", buffer) == (0x1234, 0x55AA)
