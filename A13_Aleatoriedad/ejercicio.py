# Aleatoriedad
# Genera un número secreto del 1 al 10. Solicita intentos hasta acertar, dando una pista de si el número buscado es mayor o menor. Rechaza entradas que no sean enteros del rango.

import random

secreto = random.randint(1, 10)

# El ciclo termina únicamente cuando acertamos
while True:
    try:
        intento = int(input("Ingresar un numero del 1 al 10: "))
    except ValueError:
        print("Ingresen un numero entero")
        continue
    if not 1 <= intento <= 10:
        print("Numero fuera de rango")
        continue
    if intento == secreto:
        print("Correcto")
        break
    elif intento < secreto:
        print("El numero es mayor")
    else:
        print("El numero es menor")
