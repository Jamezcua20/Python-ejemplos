""" =====================================================================
   ORDENAMIENTO POR SELECCIÓN: BATERÍAS DE WAKANDA
   =====================================================================
   Contexto: Shuri necesita determinar el orden de recarga de 6 baterías
   del escudo de Wakanda.

   Tu Misión (Requerimientos Técnicos):
   1. Almacena los 6 porcentajes de carga en una lista.
   2. Implementa el método de ordenamiento por selección de MENOR a MAYOR.
   3. Realiza como máximo un intercambio por cada iteración externa. No
      utilices sort() ni sorted().
   4. Imprime el orden de las baterías.
   =====================================================================
"""

# Buscamos primero el menor y hacemos un solo intercambio
baterias = [88, 22, 56, 9, 100, 44]
for i in range(len(baterias)-1):
    menor = i
    for j in range(i+1, len(baterias)):
        if baterias[j] < baterias[menor]:
            menor = j
    if menor != i:
        baterias[i], baterias[menor] = baterias[menor], baterias[i]
print(baterias)
