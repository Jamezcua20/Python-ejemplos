""" =====================================================================
   BUFFERS: LECTURA POR DESPLAZAMIENTO
   =====================================================================
   Contexto: Un fragmento de prueba contiene una cabecera de dos bytes
   seguida de dos palabras de datos.

   Tu Misión (Requerimientos Técnicos):
   1. Entrada hexadecimal: 01 03 00 FA 00 64.
   2. Lee los dos bytes de la cabecera.
   3. Extrae la primera palabra de datos a partir del offset 2 con
      struct.unpack_from(). No copies todo el búfer.
   =====================================================================
"""

# La cabecera ocupa los primeros dos bytes, de ahí el offset 2
import struct
buffer = bytes.fromhex("01 03 00 FA 00 64")
direccion, funcion = buffer[0], buffer[1]
medida = struct.unpack_from(">H", buffer, 2)[0]
print(direccion, funcion, medida)
