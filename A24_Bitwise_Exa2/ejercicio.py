""" =====================================================================
   CAMPOS DE UN REGISTRO
   =====================================================================
   Contexto: Un periférico virtual utiliza 3 bits de su registro para
   almacenar el modo de funcionamiento.

   Tu Misión (Requerimientos Técnicos):
   1. Declara el registro 0b10110110.
   2. Aísla los bits 4, 3 y 2 y guarda el modo anterior.
   3. Limpia esas 3 casillas y escribe el valor 2 sin alterar los demás
      bits.
   4. Reporta el modo anterior y el registro en binario.
   =====================================================================
"""

# Aislamiento del campo de 3 bits y escritura del nuevo modo
registro = 0b10110110
mascara = 0b111 << 2
modo = (registro & mascara) >> 2
nuevo_modo = 2
registro = (registro & ~mascara) | ((nuevo_modo << 2) & mascara)
print(f"Modo anterior: {modo}; registro: {registro:08b}")
