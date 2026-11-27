# Programación en Python: Ordenamientos: propulsores Mark 85

Python ya tiene `sort()`, pero el punto del ejemplo es que entiendan qué pasa dentro de un algoritmo de ordenamiento. Vamos a usar burbuja igual que en C. Una vez ordenadas las presiones, quitamos de la cuenta la más alta y la más baja. A eso se le conoce como media recortada; una mediana sería tomar el valor del centro, no promediar los tres.

## Ejercicio

Las lecturas de presión de un estabilizador de la Mark 85 presentan picos de ruido. El sensor ha tomado 5 muestras consecutivas.

1. Declara una lista de 5 lecturas de presión (MPa).
2. Ordenamiento: desarrolla el método de la burbuja de MENOR a MAYOR. [PROHIBIDO]: utilizar sort() o sorted().
3. Filtro antirruido: descarta el primer y último valor para calcular la media de las 3 lecturas centrales.
4. Reporte: imprime los datos ordenados y la media recortada en MPa.
