""" =====================================================================
   MATRICES: DIAGNÓSTICO MARK LXXXV
   =====================================================================
   Contexto: F.R.I.D.A.Y. recibe los datos de temperatura de los nodos del
   panel térmico de la armadura Mark 85.

   Tu Misión (Requerimientos Técnicos):
   1. Declara una matriz de 4 filas y 4 columnas con lecturas de
      temperatura.
   2. Cuenta los nodos individuales que superen los 200 °C.
   3. Protocolo de pérdida de línea: si los 4 nodos de una fila superan
      200 °C, registra la fila como crítica.
   4. Imprime la cuadrícula y el diagnóstico del Reactor Arc simulado.
   =====================================================================
"""

armadura = [[100, 150, 201, 120], [210, 220, 205, 230],
            [90, 100, 105, 115], [150, 199, 200, 201]]
overheating = 0
filas_criticas = []

# Recorrido de la matriz por filas
for fila in range(4):
    nodos_fila = 0
    for columna in range(4):
        if armadura[fila][columna] > 200:
            overheating += 1
            nodos_fila += 1
        print(f"{armadura[fila][columna]:4}", end=" ")
    print()
    if nodos_fila == 4:
        filas_criticas.append(fila)

print("Nodos sobrecalentados:", overheating)
if filas_criticas:
    print("EMERGENCIA. Filas criticas:", filas_criticas)
    print("Apagando Reactor Arc (simulacion)")
else:
    print("Armadura operativa")
