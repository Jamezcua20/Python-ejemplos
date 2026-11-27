# Programación en Python: Parser de palabras Modbus (simulación)

Si recuerdan el ejemplo del parser de C, modificábamos el byte alto de la última palabra entrando a su memoria. Aquí vamos a hacerlo sobre un búfer de bytes con orden explícito. OJO, no es una trama Modbus RTU completa: nos faltan dirección, función, longitud según el comando y CRC. Nos interesa trabajar con las palabras de datos.

## Ejercicio

Un transceptor recibe cuatro palabras de datos de 16 bits. Debemos modificar el byte alto de la última palabra sin alterar el resto del banco. No se trata de una trama RTU completa.

1. Declara el bytearray con las palabras 0x11AA, 0x22BB, 0x33CC, 0x44DD, en big-endian.
2. Diseña una rutina process_stream() que valide el tamaño de 8 bytes y lea la primera palabra.
3. Crea una vista del búfer y suma 0x11 al byte alto de la última palabra. Limita el resultado a 8 bits para no alterar el byte bajo.
4. Reporte de registros: imprime las 4 palabras en hexadecimal.
