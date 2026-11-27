""" =====================================================================
   BUFFER DE REPRODUCCIÓN: MEMORYVIEW
   =====================================================================
   Contexto: Un búfer de reproducción contiene cinco bytes que pueden ser
   modificados.

   Tu Misión (Requerimientos Técnicos):
   1. Inicializa un bytearray con 10, 20, 30, 40 y 50.
   2. Crea una memoryview que abarque los índices 1, 2 y 3.
   3. Escribe 99 en la primera posición de la vista. Reporta el búfer
      original para comprobar la modificación.
   4. Libera la vista.
   =====================================================================
"""

# memoryview nos permite modificar el búfer sin sacar una copia
buffer = bytearray([10, 20, 30, 40, 50])
vista = memoryview(buffer)[1:4]
vista[0] = 99
print(list(buffer))
vista.release()
