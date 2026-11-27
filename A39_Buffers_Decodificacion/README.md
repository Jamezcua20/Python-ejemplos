# Programación en Python: Decodificación de datos binarios

Supongan que recibieron por UART cuatro bytes, pero el protocolo indica que son dos enteros de 16 bits. Si los imprimen directamente no van a obtener los valores que necesitan. La librería `struct` permite indicar cómo se deben interpretar los bytes. El símbolo `>` significa big-endian y `H` representa un entero de 16 bits sin signo en este formato.

---

## Formatos de `struct`

| Formato | Significado |
|---|---|
| `>H` | Entero de 16 bits sin signo, big-endian |
| `<H` | Entero de 16 bits sin signo, little-endian |
| `>I` | Entero de 32 bits sin signo, big-endian |
| `>2H` | Dos enteros de 16 bits sin signo |

`unpack` requiere que el tamaño coincida con el formato. Cuando quieran leer solamente una parte de un búfer más largo, utilicen `unpack_from` indicando el offset. No dependan del orden de bytes de la compu para definir un protocolo.

## Ejercicio

Un equipo transmite cuatro bytes que representan dos palabras de datos de 16 bits.

1. Secuencia de entrada: 12 34 00 64 (hexadecimal).
2. Utiliza struct para interpretar las dos palabras en big-endian.
3. Imprime la primera en hexadecimal y la segunda en decimal.
