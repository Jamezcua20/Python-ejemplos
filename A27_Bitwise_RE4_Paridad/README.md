# Programación en Python: Resident Evil: máscaras y paridad

Aquí sí les pido que cuenten los bits con calma. En paridad impar, el total de unos de TODO el registro (incluido el bit de paridad) debe ser impar. Si después de verificarlo modifican los bits de datos, necesitan recalcular el bit 0. La paridad sirve para detectar ciertos errores, no para garantizar que una trama esté libre de errores.

## Ejercicio

Leon S. Kennedy encuentra una terminal de diagnóstico ficticia de Umbrella. Para aceptar la lectura, el programa debe comprobar la integridad del byte mediante paridad impar.

1. Entrada: registro = 0xCE (11001110). Mapa: bits 7-6 = mutación, bit 3 = fiebre, bit 2 = infección, bit 1 = bloqueo, bit 0 = paridad impar.
2. Fase 1: cuenta los unos de los 8 bits. Si el total es par, reporta error y no modifiques los datos.
3. Fase 2: extrae mutación y verifica fiebre E infección con una máscara combinada.
4. Fase 3: limpia los bits 7, 6 y 1. Recalcula la paridad del bit 0 y muestra el resultado. Sólo se simulan datos.
