"""
=== A38: BUFFER DE REPRODUCCIÓN ===

Contexto: Se modifica una secuencia de bytes sin crear otra lista.

Tu misión (requerimientos técnicos):
Utiliza bytearray y modifica un segmento con memoryview.
"""

buffer = bytearray([10, 20, 30, 40, 50])
vista = memoryview(buffer)[1:4]
vista[0] = 99
print(list(buffer))
vista.release()
