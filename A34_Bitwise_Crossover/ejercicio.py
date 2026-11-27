""" =====================================================================
   CROSSOVER: TRAMA DE TELEMETRÍA
   =====================================================================
   Contexto: Para cerrar el bloque de operaciones bitwise, vamos a
   integrar datos de varios subsistemas en una misma trama de telemetría.

   Tu Misión (Requerimientos Técnicos):
   1. Mapa de 16 bits: sensor = 5 (15-13), banderas = 3 (12-9), medida =
      170 (8-1), paridad impar (0).
   2. Construye la trama dejando inicialmente el bit 0 en cero.
   3. Calcula la paridad, verifica los 16 bits y recupera los campos
      mediante máscaras.
   =====================================================================
"""

# Dejamos libre el bit 0 para calcular paridad al final
sensor, flags, medida = 5, 3, 170
trama = (sensor << 13) | (flags << 9) | (medida << 1)
trama |= 1 ^ (trama.bit_count() & 1)
assert trama.bit_count() % 2 == 1
print(f"Trama: 0x{trama:04X}")
print("Sensor, flags, medida:", (trama >> 13) & 7, (trama >> 9) & 15, (trama >> 1) & 255)
