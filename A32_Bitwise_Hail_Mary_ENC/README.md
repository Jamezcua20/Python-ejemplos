# Programación en Python: Hail Mary: codificación XOR

Hay una propiedad del XOR que nos sirve un buen: si aplican dos veces la misma máscara, recuperan el dato original. OJO, esto no significa que ya hicieron un sistema de cifrado seguro. Lo utilizaremos únicamente para practicar cómo se revierte una operación bitwise.

## Ejercicio

La Hail Mary utiliza una máscara XOR para una prueba de codificación reversible (no es cifrado seguro).

1. Dato inicial = 0xA7, máscara = 0x5C.
2. Aplica XOR para obtener el dato codificado.
3. Utiliza la MISMA máscara sobre el resultado y verifica que recuperas el byte original.
