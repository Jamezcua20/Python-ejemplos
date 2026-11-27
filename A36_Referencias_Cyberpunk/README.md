# Programación en Python: Driver Cyberpunk: configuración compartida

En C pasábamos un puntero a una función para poder modificar datos que estaban fuera de ella. En Python podemos pasar un objeto mutable y modificar su contenido sin copiarlo. No estamos trabajando directamente con direcciones físicas de registros SFR; lo que vamos a modificar es un diccionario que simula la configuración.

## Ejercicio

Un controlador simulado de un brazo robótico guarda el estado de su configuración en un diccionario.

1. Declara un diccionario con ganancia = 1 y activo = False.
2. Diseña una función que reciba el diccionario y cambie ganancia a 4 y activo a True. [PROHIBIDO]: crear una copia del diccionario para hacer la modificación.
3. Imprime los datos fuera de la función.
