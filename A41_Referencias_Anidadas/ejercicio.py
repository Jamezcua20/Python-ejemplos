""" =====================================================================
   REFERENCIAS ANIDADAS: COPIAS
   =====================================================================
   Contexto: Una configuración contiene una lista interna de canales que
   puede terminar compartida entre distintas copias.

   Tu Misión (Requerimientos Técnicos):
   1. Declara un diccionario con la lista de canales [1, 2, 3].
   2. Realiza una copia superficial y una copia profunda.
   3. Modifica el primer canal a través de la copia superficial. Imprime
      las tres configuraciones y comprueba que la copia profunda no
      cambió.
   =====================================================================
"""

# Copia superficial vs. copia profunda (listas dentro de objetos)
from copy import deepcopy
original = {"canales": [1, 2, 3]}
superficial = original.copy()
profunda = deepcopy(original)
superficial["canales"][0] = 9
print(original, superficial, profunda)
assert profunda["canales"][0] == 1
