"""
=== A19: ESCUDO DE WAKANDA ===

Contexto: Matriz de energía de tres filas por cinco sectores.

Tu misión (requerimientos técnicos):
Calcula promedios por columna, brecha mínima y diferencia máxima-mínima.
"""

shield = [[85, 90, 72, 80, 93], [60, 95, 65, 75, 99], [70, 80, 10, 85, 90]]
sectores = ["Norte", "Sur", "Este", "Oeste", "Central"]
for sector, columna in zip(sectores, zip(*shield)):
    print(f"{sector}: {sum(columna)/len(columna):.2f}%")
celdas = [(v, f, c) for f, fila in enumerate(shield) for c, v in enumerate(fila)]
minimo, f, c = min(celdas)
maximo = max(v for v, _, _ in celdas)
print(f"Brecha [{f}][{c}] = {minimo}%, desbalance {maximo-minimo}%")
