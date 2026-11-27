""" =====================================================================
   PROTOCOLO DE INVERSIÓN
   =====================================================================
   Contexto: La terminal recibe un byte de prueba cuyo orden de bits debe
   invertirse para su interpretación.

   Tu Misión (Requerimientos Técnicos):
   1. Declara el dato 0x96.
   2. Diseña una función que lea cada bit y lo coloque en la posición
      contraria (7-i). No utilices NOT para invertir las posiciones.
   3. Aplica la función 2 veces y verifica que recuperas el dato original.
   =====================================================================
"""

# No es complemento: cambiamos la posición de cada bit
def invertir_bits(dato):
    resultado = 0
    for i in range(8):
        resultado |= ((dato >> i) & 1) << (7-i)
    return resultado

original = 0x96
invertido = invertir_bits(original)
print(f"{original:08b} -> {invertido:08b}")
assert invertir_bits(invertido) == original
