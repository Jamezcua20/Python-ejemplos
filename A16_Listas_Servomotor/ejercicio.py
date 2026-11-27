"""
=== LISTAS: TRAYECTORIA DE UN SERVOMOTOR ===

Guarda cinco posiciones de prueba (0 a 180 grados) de un brazo robótico. Construye otra lista con las posiciones en orden inverso. Imprime ambas sin modificar la trayectoria original.
"""

sec_inicial = [0, 30, 90, 120, 180]
sec_reversion = []

# Comenzamos desde la ultima posicion de la lista
for i in range(len(sec_inicial) - 1, -1, -1):
    sec_reversion.append(sec_inicial[i])

print("Secuencia inicial:", sec_inicial)
print("Secuencia de regreso:", sec_reversion)

# OJO, también podemos hacer esto con sec_inicial[::-1]
# Pero el punto del ejercicio es que entiendan el recorrido de indices
