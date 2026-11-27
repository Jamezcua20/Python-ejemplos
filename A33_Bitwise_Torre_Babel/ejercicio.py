""" =====================================================================
   TORRE DE BABEL: ORDEN DE BYTES
   =====================================================================
   Contexto: Dos terminales interpretan los bytes de una palabra en
   distinto orden.

   Tu Misión (Requerimientos Técnicos):
   1. Declara la palabra 0x12AB.
   2. Aísla el byte bajo y el alto; intercambia sus posiciones con
      desplazamientos.
   3. Imprime la representación en big-endian y little-endian del dato
      inicial.
   =====================================================================
"""

# Intercambio de bytes, no de bits individuales
palabra = 0x12AB
intercambiada = ((palabra & 0xFF) << 8) | ((palabra >> 8) & 0xFF)
print(f"0x{palabra:04X} -> 0x{intercambiada:04X}")
print("Big endian:", palabra.to_bytes(2, "big").hex(" "))
print("Little endian:", palabra.to_bytes(2, "little").hex(" "))
