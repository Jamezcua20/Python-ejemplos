""" =====================================================================
   PARSER DE PALABRAS MODBUS (SIMULACIÓN)
   =====================================================================
   Contexto: Un transceptor recibe cuatro palabras de datos de 16 bits.
   Debemos modificar el byte alto de la última palabra sin alterar el
   resto del banco. No se trata de una trama RTU completa.

   Tu Misión (Requerimientos Técnicos):
   1. Declara el bytearray con las palabras 0x11AA, 0x22BB, 0x33CC,
      0x44DD, en big-endian.
   2. Diseña una rutina process_stream() que valide el tamaño de 8 bytes y
      lea la primera palabra.
   3. Crea una vista del búfer y suma 0x11 al byte alto de la última
      palabra. Limita el resultado a 8 bits para no alterar el byte bajo.
   4. Reporte de registros: imprime las 4 palabras en hexadecimal.
   =====================================================================
"""

# Trabajamos con 4 palabras, no con una trama RTU completa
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
