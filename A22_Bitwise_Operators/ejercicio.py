# Operaciones bitwise
# Utiliza dos valores de ocho bits para mostrar el resultado de AND, OR, XOR, NOT y los desplazamientos. Imprime cada resultado en binario y hexadecimal. Para las operaciones que puedan exceder ocho bits, conserva sólo los ocho inferiores.

# Registros de prueba de 8 bits (OJO con el complemento)
a, b = 0b10101100, 0b00111100
for nombre, resultado in [("AND", a & b), ("OR", a | b), ("XOR", a ^ b),
                          ("NOT", ~a & 0xFF), ("LSHIFT", (a << 1) & 0xFF), ("RSHIFT", a >> 1)]:
    print(f"{nombre:7} {resultado:08b} 0x{resultado:02X}")
