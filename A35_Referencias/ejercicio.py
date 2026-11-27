# Referencias y mutabilidad
# Crea una lista, asígnala a un segundo nombre y crea una copia aparte. Modifica la primera posición mediante el segundo nombre y compara los tres resultados. Repite una asignación con enteros para contrastar el comportamiento.

# Dos nombres pueden hacer referencia a una misma lista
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
