# Programación en Python: Buffers: inversión in-place

Para cerrar este bloque vamos a invertir un búfer sin declarar otro de 16 bytes. Dibujen el primer y el último índice; intercambien esos valores y después avancen una casilla desde cada extremo hacia el centro. No ocupan ordenar los valores, nomás cambiar su posición. El mismo algoritmo funciona aunque los bytes no estén previamente ordenados.

## Ejercicio

Dado un arreglo lineal de 16 bytes que representa un búfer de datos, se requiere invertir el orden directamente en su almacenamiento.

1. Diseña una función que reciba el búfer.
2. Intercambia los extremos con dos índices y una variable temporal, avanzando hacia el centro.
3. [PROHIBIDO]: utilizar reverse() o declarar otro arreglo dentro de la función.
4. Imprime el resultado y comprueba que el algoritmo funciona también con un búfer vacío, uno de un byte y otro de longitud impar.
