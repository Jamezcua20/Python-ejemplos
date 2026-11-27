"""
=== A44: INVERSIÓN IN-PLACE ===

Contexto: Un bloque de 16 bytes debe invertirse sin un arreglo auxiliar.

Tu misión (requerimientos técnicos):
Intercambia extremos usando dos índices y una variable temporal conceptual; verifica el resultado.
"""

def invertir(buffer):
    izquierda, derecha = 0, len(buffer)-1
    while izquierda < derecha:
        buffer[izquierda], buffer[derecha] = buffer[derecha], buffer[izquierda]
        izquierda += 1
        derecha -= 1

buffer = bytearray.fromhex("0A 0B 0C 0D 0E 0F 10 11 22 33 44 55 66 77 88 99")
esperado = bytes(reversed(buffer))
invertir(buffer)
print(buffer.hex(" ").upper())
assert buffer == esperado
