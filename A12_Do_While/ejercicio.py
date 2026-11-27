"""
=== MENÚS REPETITIVOS (EQUIVALENTE A DO-WHILE) ===

Desarrolla el menú de diagnóstico de la Baticomputadora. La opción 1 muestra el diagnóstico; la opción 0 termina el programa. Cualquier otra opción muestra un error y vuelve a solicitar un comando.
"""

# El menu se ejecuta al menos una vez, el break nos saca del while
while True:
    opcion = input("1=Diagnóstico, 0=Salir: ").strip()
    if opcion == "0":
        break
    if opcion == "1":
        print("Diagnóstico correcto")
    else:
        print("Opción inválida")
