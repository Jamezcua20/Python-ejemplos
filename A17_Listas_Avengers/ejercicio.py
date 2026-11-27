""" =====================================================================
   DESAFÍO NIVEL AVENGERS: VERONICA
   =====================================================================
   Contexto: El satélite de Industrias Stark ha detectado seis asteroides
   que se aproximan a la Tierra. El sistema VERONICA tiene que determinar
   cuáles requieren atención inmediata.

   Tu Misión (Requerimientos Técnicos):
   1. Declara dos listas con seis elementos: masa (toneladas) y distancia
      (miles de km).
   2. Filtro de amenaza crítica: marca con un 1 los objetos con masa MAYOR
      a 50 y distancia MENOR a 200. Los demás deben quedar en 0.
   3. De los objetos marcados, reporta el índice y la distancia del más
      cercano. Si no hay ninguno, avisa.
   =====================================================================
"""

masas = [10, 55, 120, 70, 48, 62]
distancias = [40, 300, 90, 120, 20, 80]
amenazas = [0] * 6
indice = None

# Filtro de amenazas y localizacion de la mas cercana
for i in range(len(masas)):
    if masas[i] > 50 and distancias[i] < 200:
        amenazas[i] = 1
        if indice is None or distancias[i] < distancias[indice]:
            indice = i

print("Amenazas criticas:", amenazas)
if indice is None:
    print("No se detectaron amenazas criticas")
else:
    print(f"Objetivo prioritario: indice {indice}, distancia {distancias[indice]} mil km")
