"""
=== A35: REFERENCIAS Y MUTABILIDAD ===

Contexto: Equivalente conceptual a la introducción a punteros en C.

Tu misión (requerimientos técnicos):
Demuestra alias, copia e inmutabilidad con enteros y listas.
"""

original = [10, 20, 30]
alias = original
copia = original.copy()
alias[0] = 99
print(original, alias, copia)
numero = 10
otro = numero
otro += 1
print(numero, otro)
assert original is alias and original is not copia
