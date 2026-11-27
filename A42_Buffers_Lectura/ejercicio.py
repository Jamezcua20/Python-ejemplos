"""
=== A42: LECTURA POR DESPLAZAMIENTO ===

Contexto: Registro binario con cabecera y carga útil.

Tu misión (requerimientos técnicos):
Usa desplazamientos y struct.unpack_from para extraer un valor sin copiar todo el buffer.
"""

import struct
buffer = bytes.fromhex("01 03 00 FA 00 64")
direccion, funcion = buffer[0], buffer[1]
medida = struct.unpack_from(">H", buffer, 2)[0]
print(direccion, funcion, medida)
