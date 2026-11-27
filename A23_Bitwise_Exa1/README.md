# Programación en Python: Operaciones bitwise: calentamiento

Antes de hacer cosas más complicadas, vamos a encender, apagar, leer e invertir bits por separado. Recuerden que el bit 0 es el de la derecha. No tienen que escribir todas las máscaras a mano; con `1 << posición` ya las pueden generar.

## Ejercicio

Vamos a simular las operaciones que haríamos sobre un registro de control de 8 bits.

1. Inicializa registro en 0x00.
2. OR: enciende exclusivamente el bit 3.
3. XOR: invierte dos veces el estado del bit 0.
4. AND: fuerza el bit 5 en 1 y posteriormente verifica si está activo.
5. AND + NOT: apaga exclusivamente el bit 5 e imprime el estado final.
