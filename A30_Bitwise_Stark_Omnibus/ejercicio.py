""" =====================================================================
   STARK INDUSTRIES: OMNIBUS
   =====================================================================
   Contexto: Industrias Stark dispone de una palabra de 16 bits para
   identificar un dispositivo y reportar su estado.

   Tu Misión (Requerimientos Técnicos):
   1. Mapa: bits 15-12 = identificador 3, bits 11-4 = valor 175, bits 3-0
      = banderas 5.
   2. Construye la palabra usando desplazamientos y OR.
   3. Aísla cada campo mediante máscaras y desplazamientos. Imprime los
      resultados.
   =====================================================================
"""

# Mapeo del registro de 16 bits: 4 | 8 | 4
id_dispositivo, valor, flags = 3, 175, 5
trama = (id_dispositivo << 12) | (valor << 4) | flags
print(f"Trama: 0x{trama:04X}")
print((trama >> 12) & 15, (trama >> 4) & 255, trama & 15)
