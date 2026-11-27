""" =====================================================================
   BUFFERS: INVERSIÓN IN-PLACE
   =====================================================================
   Contexto: Dado un arreglo lineal de 16 bytes que representa un búfer de
   datos, se requiere invertir el orden directamente en su almacenamiento.

   Tu Misión (Requerimientos Técnicos):
   1. Diseña una función que reciba el búfer.
   2. Intercambia los extremos con dos índices y una variable temporal,
      avanzando hacia el centro.
   3. [PROHIBIDO]: utilizar reverse() o declarar otro arreglo dentro de la
      función.
   4. Imprime el resultado y comprueba que el algoritmo funciona también
      con un búfer vacío, uno de un byte y otro de longitud impar.
   =====================================================================
"""

def invertir(buffer):
    izquierda = 0
    derecha = len(buffer) - 1
    # Intercambio de los extremos, avanzamos hacia el centro
    while izquierda < derecha:
        temp = buffer[izquierda]
        buffer[izquierda] = buffer[derecha]
        buffer[derecha] = temp
        izquierda += 1
        derecha -= 1

buffer = bytearray.fromhex("0A 0B 0C 0D 0E 0F 10 11 22 33 44 55 66 77 88 99")
# La copia es únicamente para validar, NO forma parte del algoritmo
esperado = bytes(reversed(buffer))
invertir(buffer)
print(buffer.hex(" ").upper())
assert buffer == esperado
for prueba in (bytearray(), bytearray([1]), bytearray([8, 2, 1])):
    esperado = bytes(reversed(prueba))
    invertir(prueba)
    assert prueba == esperado
