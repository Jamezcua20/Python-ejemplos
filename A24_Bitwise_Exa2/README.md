# Programación en Python: Campos de un registro

Hasta ahorita le hemos estado moviendo a los registros de un bit a la vez. ¿Qué pasa si el modo de operación ocupa tres bits? Para leerlo aplicamos una máscara y desplazamos el resultado; para escribirlo primero limpiamos esas casillas y después metemos el nuevo valor. No borren todo el registro.

## Ejercicio

Un periférico virtual utiliza 3 bits de su registro para almacenar el modo de funcionamiento.

1. Declara el registro 0b10110110.
2. Aísla los bits 4, 3 y 2 y guarda el modo anterior.
3. Limpia esas 3 casillas y escribe el valor 2 sin alterar los demás bits.
4. Reporta el modo anterior y el registro en binario.
