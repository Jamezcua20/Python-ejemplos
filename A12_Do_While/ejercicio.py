"""
=== A12: MENÚ REPETITIVO ===

Contexto: Terminal de mantenimiento de la Baticomputadora.

Tu misión (requerimientos técnicos):
Ejecuta el menú al menos una vez y termina con la opción 0.
"""

while True:
    opcion = input("1=Diagnóstico, 0=Salir: ").strip()
    if opcion == "0":
        break
    if opcion == "1":
        print("Diagnóstico correcto")
    else:
        print("Opción inválida")
