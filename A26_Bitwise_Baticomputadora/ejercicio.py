"""
=== A26: BATICOMPUTADORA ===

Contexto: Registro de ocho sensores de un laboratorio.

Tu misión (requerimientos técnicos):
Activa y desactiva un canal por índice; identifica sensores activos.
"""

registro = 0b00101101
canal = 6
registro |= 1 << canal
registro &= ~(1 << 2)
activos = [i for i in range(8) if registro & (1 << i)]
print(f"Registro: {registro:08b}; canales: {activos}")
