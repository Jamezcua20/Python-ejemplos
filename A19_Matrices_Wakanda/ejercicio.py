""" =====================================================================
   MATRICES: ESCUDO DE WAKANDA
   =====================================================================
   Contexto: Shuri necesita revisar la distribución de energía de los
   generadores del escudo de Wakanda.

   Tu Misión (Requerimientos Técnicos):
   1. Declara una matriz de 3 filas y 5 columnas con porcentajes de carga
      de 0 a 100.
   2. Recorre la matriz por columnas y calcula el promedio de cada sector:
      Norte, Sur, Este, Oeste y Central.
   3. Localiza la brecha: guarda la coordenada [fila][columna] de la celda
      con menor energía.
   4. Calcula la diferencia directa entre los valores máximo y mínimo de
      todo el escudo.
   =====================================================================
"""

shield = [[85, 90, 72, 80, 93], [60, 95, 65, 75, 99], [70, 80, 10, 85, 90]]
sectores = ["Norte", "Sur", "Este", "Oeste", "Central"]
minimo = maximo = shield[0][0]
brecha_fila = brecha_col = 0

# Dejamos fija la columna mientras recorremos las 3 filas
for c in range(5):
    suma = 0
    for f in range(3):
        energia = shield[f][c]
        suma += energia
        if energia < minimo:
            minimo = energia
            brecha_fila, brecha_col = f, c
        if energia > maximo:
            maximo = energia
    print(f"Sector {sectores[c]}: {suma / 3:.2f}%")

print(f"Brecha [{brecha_fila}][{brecha_col}]: {minimo}%")
print(f"Desbalance: {maximo - minimo} puntos porcentuales")
