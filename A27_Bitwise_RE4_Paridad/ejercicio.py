""" =====================================================================
   RESIDENT EVIL: MÁSCARAS Y PARIDAD
   =====================================================================
   Contexto: Leon S. Kennedy encuentra una terminal de diagnóstico
   ficticia de Umbrella. Para aceptar la lectura, el programa debe
   comprobar la integridad del byte mediante paridad impar.

   Tu Misión (Requerimientos Técnicos):
   1. Entrada: registro = 0xCE (11001110). Mapa: bits 7-6 = mutación, bit
      3 = fiebre, bit 2 = infección, bit 1 = bloqueo, bit 0 = paridad
      impar.
   2. Fase 1: cuenta los unos de los 8 bits. Si el total es par, reporta
      error y no modifiques los datos.
   3. Fase 2: extrae mutación y verifica fiebre E infección con una
      máscara combinada.
   4. Fase 3: limpia los bits 7, 6 y 1. Recalcula la paridad del bit 0 y
      muestra el resultado. Sólo se simulan datos.
   =====================================================================
"""

registro = 0xCE
contador = 0

# Fase 1: Verificacion de paridad (se incluye el bit 0)
for i in range(8):
    if registro & (1 << i):
        contador += 1

if contador % 2 == 0:
    print("ERROR: Datos corruptos")
else:
    print("Paridad impar correcta")
    # Fase 2: Diagnostico del registro
    mutacion = (registro >> 6) & 0b11
    print("Nivel de mutacion:", mutacion)
    mascara_sintomas = (1 << 3) | (1 << 2)
    if (registro & mascara_sintomas) == mascara_sintomas:
        print("Sintomatologia severa detectada")

    # Fase 3: Limpiar los campos y recalcular paridad
    registro &= ~((0b11 << 6) | (1 << 1) | 1)
    contador = 0
    for i in range(1, 8):
        if registro & (1 << i):
            contador += 1
    if contador % 2 == 0:
        registro |= 1
    print(f"Registro final: 0x{registro:02X}")
    assert registro.bit_count() % 2 == 1
