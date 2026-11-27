""" =====================================================================
   HAIL MARY: SECUENCIADOR
   =====================================================================
   Contexto: El panel de indicadores de la Hail Mary utiliza un registro
   de ocho bits para representar una secuencia de encendido.

   Tu Misión (Requerimientos Técnicos):
   1. Inicializa registro = 0b10000001.
   2. Antes de desplazar a la izquierda, guarda el estado del bit 7.
      Inserta ese bit en la casilla 0.
   3. Realiza 8 rotaciones e imprime cada estado. Comprueba que regresa al
      patrón inicial.
   =====================================================================
"""

registro = 0b10000001
original = registro

for i in range(8):
    print(f"Paso {i}: {registro:08b}")
    # Guardamos el bit 7 antes de hacer el desplazamiento
    bit_alto = (registro >> 7) & 1
    registro = ((registro << 1) & 0xFF) | bit_alto

assert registro == original
