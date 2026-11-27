"""
=== A13: NÚMERO SECRETO ===

Contexto: Reto de calibración de un código secreto.

Tu misión (requerimientos técnicos):
Genera un número de 1 a 10 y da pistas para encontrarlo.
"""

import random
secreto = random.Random(42).randint(1, 10)
for intento in (5, 2, 1, 3):
    print(f"Intento: {intento}")
    if intento == secreto:
        print("Correcto")
        break
    print("Más alto" if intento < secreto else "Más bajo")
