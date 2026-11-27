# Programación en Python: Buffers: recalibración de registros

Si para leer una palabra a partir de cierta posición utilizamos `unpack_from`, para escribirla directamente usamos `pack_into`. No necesitan construir otra trama completa para cambiar dos bytes. OJO, revisen cuántos bytes tiene reservado el búfer antes de intentar escribirle.

## Ejercicio

La terminal de diagnóstico de la Ishimura necesita modificar una palabra dentro de un banco de telemetría simulado.

1. Declara un bytearray de 4 bytes.
2. Guarda 0x1234 y 0xABCD en big-endian utilizando struct.pack_into().
3. Modifica únicamente la segunda palabra a 0x55AA.
4. Imprime el estado inicial y final y verifica que la primera palabra no sufrió cambios.
