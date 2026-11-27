""" =====================================================================
   HAIL MARY: CODIFICACIÓN XOR
   =====================================================================
   Contexto: La Hail Mary utiliza una máscara XOR para una prueba de
   codificación reversible (no es cifrado seguro).

   Tu Misión (Requerimientos Técnicos):
   1. Dato inicial = 0xA7, máscara = 0x5C.
   2. Aplica XOR para obtener el dato codificado.
   3. Utiliza la MISMA máscara sobre el resultado y verifica que recuperas
      el byte original.
   =====================================================================
"""

# Aplicamos 2 veces la misma máscara XOR
dato, mascara = 0xA7, 0x5C
codificado = dato ^ mascara
recuperado = codificado ^ mascara
print(f"0x{dato:02X} -> 0x{codificado:02X} -> 0x{recuperado:02X}")
assert recuperado == dato
