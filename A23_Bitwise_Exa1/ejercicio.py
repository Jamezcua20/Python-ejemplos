""" =====================================================================
   OPERACIONES BITWISE: CALENTAMIENTO
   =====================================================================
   Contexto: Vamos a simular las operaciones que haríamos sobre un
   registro de control de 8 bits.

   Tu Misión (Requerimientos Técnicos):
   1. Inicializa registro en 0x00.
   2. OR: enciende exclusivamente el bit 3.
   3. XOR: invierte dos veces el estado del bit 0.
   4. AND: fuerza el bit 5 en 1 y posteriormente verifica si está activo.
   5. AND + NOT: apaga exclusivamente el bit 5 e imprime el estado final.
   =====================================================================
"""

# Empezamos con un registro apagado
registro = 0
registro |= 1 << 3
print(f"OR: {registro:08b}")
for _ in range(2):
    registro ^= 1 << 0
    print(f"XOR: {registro:08b}")
registro |= 1 << 5
print("Bit 5 activo:", bool(registro & (1 << 5)))
registro &= ~(1 << 5)
print(f"Final: {registro:08b}")
