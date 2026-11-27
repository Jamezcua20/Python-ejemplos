""" =====================================================================
   BATICOMPUTADORA: BANCO DE SENSORES
   =====================================================================
   Contexto: La Baticomputadora monitorea ocho sensores utilizando un solo
   registro.

   Tu Misión (Requerimientos Técnicos):
   1. Inicializa registro = 0b00101101.
   2. Genera una máscara dinámica para encender el canal 6. Apaga el canal
      2.
   3. Recorre los bits del 0 al 7 y reporta los canales que quedaron
      activos.
   =====================================================================
"""

# El canal que ocupamos modificar determina la máscara
registro = 0b00101101
canal = 6
registro |= 1 << canal
registro &= ~(1 << 2)
activos = [i for i in range(8) if registro & (1 << i)]
print(f"Registro: {registro:08b}; canales: {activos}")
