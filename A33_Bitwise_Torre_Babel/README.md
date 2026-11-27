# Programación en Python: Torre de Babel: orden de bytes

Si un dispositivo manda primero el byte alto y otro espera primero el bajo, pueden terminar leyendo un número totalmente distinto aunque hayan recibido los mismos dos bytes. A eso se refiere el orden de bytes o endianness. No confundan intercambiar los dos bytes con invertir cada uno de los bits.

## Ejercicio

Dos terminales interpretan los bytes de una palabra en distinto orden.

1. Declara la palabra 0x12AB.
2. Aísla el byte bajo y el alto; intercambia sus posiciones con desplazamientos.
3. Imprime la representación en big-endian y little-endian del dato inicial.
