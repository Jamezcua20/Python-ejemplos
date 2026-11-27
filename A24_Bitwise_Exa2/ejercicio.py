"""
=== A24: CAMPOS DE UN REGISTRO ===

Contexto: Configuración de un periférico virtual.

Tu misión (requerimientos técnicos):
Extrae un campo de tres bits, sustituye su valor sin alterar el resto.
"""

registro = 0b10110110
mascara = 0b111 << 2
modo = (registro & mascara) >> 2
nuevo_modo = 2
registro = (registro & ~mascara) | ((nuevo_modo << 2) & mascara)
print(f"Modo anterior: {modo}; registro: {registro:08b}")
