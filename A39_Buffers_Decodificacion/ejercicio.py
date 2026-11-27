""" =====================================================================
   DECODIFICACIÓN DE DATOS BINARIOS
   =====================================================================
   Contexto: Un equipo transmite cuatro bytes que representan dos palabras
   de datos de 16 bits.

   Tu Misión (Requerimientos Técnicos):
   1. Secuencia de entrada: 12 34 00 64 (hexadecimal).
   2. Utiliza struct para interpretar las dos palabras en big-endian.
   3. Imprime la primera en hexadecimal y la segunda en decimal.
   =====================================================================
"""

# H = entero de 16 bits sin signo, > = big-endian
import struct
trama = bytes.fromhex("12 34 00 64")
sensor, valor = struct.unpack(">HH", trama)
print(f"Sensor: 0x{sensor:04X}; valor: {valor}")
