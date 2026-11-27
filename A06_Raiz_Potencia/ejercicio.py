# Raíces y potencias
# Un robot se desplaza 3 m en X y 4 m en Y. Calcula la distancia en línea recta entre su posición inicial y la final. Imprime el resultado con dos decimales.

# Calculamos la hipotenusa (desplazamiento en X y Y)
import math
dx, dy = 3.0, 4.0
distancia = math.sqrt(dx**2 + dy**2)
print(f"Distancia: {distancia:.2f} m")
