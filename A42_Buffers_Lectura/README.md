# Programación en Python: Buffers: lectura por desplazamiento

En C movíamos un puntero cierta cantidad de posiciones para llegar a donde nos interesaba. Aquí podemos indicar directamente un offset en bytes con `struct.unpack_from()`. Si el dato que buscan comienza después de una cabecera de dos bytes, el desplazamiento debe ser 2, no 1. Recuerden que se cuenta desde cero.

## Ejercicio

Un fragmento de prueba contiene una cabecera de dos bytes seguida de dos palabras de datos.

1. Entrada hexadecimal: 01 03 00 FA 00 64.
2. Lee los dos bytes de la cabecera.
3. Extrae la primera palabra de datos a partir del offset 2 con struct.unpack_from(). No copies todo el búfer.
