"""
Se requiere registrar y analizar el comportamiento térmico de un motor eléctrico durante un turno. Guarda seis temperaturas, recorre la lista para obtener el promedio y la máxima absoluta. Muestra ambas con dos decimales.
"""

# Lecturas de prueba del motor (pueden cambiar los valores)
temperaturas = [41.5, 43.2, 46.0, 49.2, 47.1, 45.3]
promt = 0.0
tmax = temperaturas[0]

# Calculo de metricas sin utilizar sum() ni max()
for temperatura in temperaturas:
    promt += temperatura
    if temperatura > tmax:
        tmax = temperatura

print(f"Temperatura promedio: {promt / len(temperaturas):.2f} °C")
print(f"Temperatura maxima: {tmax:.2f} °C")
