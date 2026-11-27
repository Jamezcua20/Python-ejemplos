""" =====================================================================
   ORDENAMIENTOS: PROPULSORES MARK 85
   =====================================================================
   Contexto: Las lecturas de presión de un estabilizador de la Mark 85
   presentan picos de ruido. El sensor ha tomado 5 muestras consecutivas.

   Tu Misión (Requerimientos Técnicos):
   1. Declara una lista de 5 lecturas de presión (MPa).
   2. Ordenamiento: desarrolla el método de la burbuja de MENOR a MAYOR.
      [PROHIBIDO]: utilizar sort() o sorted().
   3. Filtro antirruido: descarta el primer y último valor para calcular
      la media de las 3 lecturas centrales.
   4. Reporte: imprime los datos ordenados y la media recortada en MPa.
   =====================================================================
"""

# Ordenamiento por burbuja, después promediamos las 3 lecturas centrales
presiones = [12.0, 11.8, 90.0, 12.2, 1.0]
for fin in range(len(presiones)-1, 0, -1):
    for i in range(fin):
        if presiones[i] > presiones[i+1]:
            presiones[i], presiones[i+1] = presiones[i+1], presiones[i]
centrales = presiones[1:-1]
print(presiones)
print(f"Media recortada: {sum(centrales)/len(centrales):.2f} MPa")
