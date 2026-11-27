# Programación en Python: Feed de datos: iteradores

Cuando hacíamos aritmética de punteros en C podíamos leer una posición y después avanzar a la que sigue. Python tiene iteradores que sirven para recorrer datos sin que tengamos que estar llevando el índice a mano. `next()` nos entrega un elemento y avanza el recorrido. No es un puntero de memoria, aunque para esta tarea nos recuerda a uno.

## Ejercicio

El sistema de adquisición recibe cuatro lecturas consecutivas. La primera se utilizará como cabecera de prueba.

1. Crea un iterador a partir de las cuatro lecturas.
2. Utiliza next() para extraer la primera muestra.
3. Recorre el resto del iterador sin volver a inicializarlo.
