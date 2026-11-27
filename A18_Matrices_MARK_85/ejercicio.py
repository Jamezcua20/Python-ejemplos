"""
=== A18: DIAGNÓSTICO MARK 85 ===

Contexto: Panel térmico de 4 × 4 nodos.

Tu misión (requerimientos técnicos):
Cuenta nodos superiores a 200 °C y detecta filas completamente sobrecalentadas.
"""

armadura = [[100, 150, 201, 120], [210, 220, 205, 230],
            [90, 100, 105, 115], [150, 199, 200, 201]]
danados = sum(t > 200 for fila in armadura for t in fila)
criticas = [i for i, fila in enumerate(armadura) if all(t > 200 for t in fila)]
for fila in armadura:
    print(" ".join(f"{t:3}" for t in fila))
print("Nodos críticos:", danados)
print("Apagado" if criticas else "Operativo", criticas)
