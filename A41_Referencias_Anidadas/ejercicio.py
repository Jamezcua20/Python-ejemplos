"""
=== A41: REFERENCIAS ANIDADAS ===

Contexto: Varias configuraciones contienen listas internas.

Tu misión (requerimientos técnicos):
Compara copia superficial y profunda para evitar cambios compartidos involuntarios.
"""

from copy import deepcopy
original = {"canales": [1, 2, 3]}
superficial = original.copy()
profunda = deepcopy(original)
superficial["canales"][0] = 9
print(original, superficial, profunda)
assert profunda["canales"][0] == 1
