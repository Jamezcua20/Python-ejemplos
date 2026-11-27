"""
=== A21: SELECCIÓN ===

Contexto: Balance de seis baterías del escudo Wakanda.

Tu misión (requerimientos técnicos):
Ordena de menor a mayor usando selección, con un intercambio por pasada como máximo.
"""

baterias = [88, 22, 56, 9, 100, 44]
for i in range(len(baterias)-1):
    menor = i
    for j in range(i+1, len(baterias)):
        if baterias[j] < baterias[menor]:
            menor = j
    if menor != i:
        baterias[i], baterias[menor] = baterias[menor], baterias[i]
print(baterias)
