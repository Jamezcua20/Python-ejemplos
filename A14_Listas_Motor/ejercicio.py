"""
=== A14: TEMPERATURA DE MOTOR ===

Contexto: Seis lecturas térmicas durante un turno de trabajo.

Tu misión (requerimientos técnicos):
Calcula promedio y máximo recorriendo una lista.
"""

temperaturas = [41.5, 43.2, 46.0, 49.2, 47.1, 45.3]
suma = 0.0
maxima = temperaturas[0]
for temperatura in temperaturas:
    suma += temperatura
    if temperatura > maxima:
        maxima = temperatura
print(f"Promedio: {suma / len(temperaturas):.2f} °C")
print(f"Pico: {maxima:.2f} °C")
