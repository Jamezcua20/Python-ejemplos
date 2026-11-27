# Programación en Python: Ordenamiento por selección: baterías de Wakanda

Ahora en lugar de intercambiar cada que encontremos dos elementos desordenados, vamos a buscar el menor de todo el bloque y al terminar hacemos el intercambio. El ahorro está en la cantidad de escrituras, no en que deje de hacer comparaciones. Revisen cómo cambia el índice del mínimo en cada vuelta.

## Ejercicio

Shuri necesita determinar el orden de recarga de 6 baterías del escudo de Wakanda.

1. Almacena los 6 porcentajes de carga en una lista.
2. Implementa el método de ordenamiento por selección de MENOR a MAYOR.
3. Realiza como máximo un intercambio por cada iteración externa. No utilices sort() ni sorted().
4. Imprime el orden de las baterías.
