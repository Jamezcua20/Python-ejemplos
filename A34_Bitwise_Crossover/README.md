# Programación en Python: Crossover: trama de telemetría

Este ejercicio junta varias de las cosas que vimos desde A22. Antes de comenzar a programar, ubiquen los campos de la trama, revisen cuántos bits necesita cada uno y dejen el bit de paridad hasta el final. No intenten resolver todo con una sola expresión si aún no entienden qué hace cada máscara.

## Ejercicio

Para cerrar el bloque de operaciones bitwise, vamos a integrar datos de varios subsistemas en una misma trama de telemetría.

1. Mapa de 16 bits: sensor = 5 (15-13), banderas = 3 (12-9), medida = 170 (8-1), paridad impar (0).
2. Construye la trama dejando inicialmente el bit 0 en cero.
3. Calcula la paridad, verifica los 16 bits y recupera los campos mediante máscaras.
