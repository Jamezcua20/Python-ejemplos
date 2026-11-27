# Programación en Python: Hail Mary: empaquetado de telemetría

Un byte tiene dos grupos de cuatro bits (nibbles). Podemos guardar dos valores de 0 a 15 dentro del mismo byte si desplazamos el primero cuatro posiciones y colocamos el segundo abajo. Si meten un número mayor a 15, van a invadir el campo vecino.

## Ejercicio

La terminal de la Hail Mary tiene que transmitir dos mediciones codificadas dentro de un solo byte.

1. Declara energía = 9 y temperatura codificada = 12. Ambos datos deben estar entre 0 y 15.
2. Empaquetado: energía en bits 7-4, temperatura en bits 3-0.
3. Imprime el byte en hexadecimal y recupera los dos valores originales.
