""" =====================================================================
   HAIL MARY: EMPAQUETADO DE TELEMETRÍA
   =====================================================================
   Contexto: La terminal de la Hail Mary tiene que transmitir dos
   mediciones codificadas dentro de un solo byte.

   Tu Misión (Requerimientos Técnicos):
   1. Declara energía = 9 y temperatura codificada = 12. Ambos datos deben
      estar entre 0 y 15.
   2. Empaquetado: energía en bits 7-4, temperatura en bits 3-0.
   3. Imprime el byte en hexadecimal y recupera los dos valores
      originales.
   =====================================================================
"""

# 4 bits para cada dato (nibble alto y bajo)
energia, temperatura = 9, 12
assert 0 <= energia <= 15 and 0 <= temperatura <= 15
dato = (energia << 4) | temperatura
print(f"Trama: 0x{dato:02X}")
print("Campos:", (dato >> 4) & 15, dato & 15)
