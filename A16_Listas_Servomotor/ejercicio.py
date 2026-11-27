"""
=== A16: INVERSIÓN DE TRAYECTORIA ===

Contexto: El brazo robótico debe regresar al punto inicial.

Tu misión (requerimientos técnicos):
Copia cinco posiciones en orden inverso sin alterar la secuencia original.
"""

ida = [0, 30, 90, 120, 180]
regreso = ida[::-1]
print("Ida:", ida)
print("Regreso:", regreso)
assert ida == regreso[::-1]
