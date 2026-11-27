"""
=== A17: VERONICA ===

Contexto: El satélite Stark detecta seis objetos que se aproximan a la Tierra.

Tu misión (requerimientos técnicos):
Marca los objetos de masa superior a 50 y distancia inferior a 200; identifica el más cercano.
"""

masas = [10, 55, 120, 70, 48, 62]
distancias = [40, 300, 90, 120, 20, 80]
amenazas = [m > 50 and d < 200 for m, d in zip(masas, distancias)]
candidatos = [i for i, critica in enumerate(amenazas) if critica]
print("Amenazas:", amenazas)
if candidatos:
    indice = min(candidatos, key=lambda i: distancias[i])
    print(f"Prioridad: objeto {indice + 1}, distancia {distancias[indice]}")
