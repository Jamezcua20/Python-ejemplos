"""
=== A05: DATOS Y CADENAS ===

Contexto: Registro de personal del laboratorio.

Tu misión (requerimientos técnicos):
Solicita nombre y edad; muestra una ficha usando f-strings.
"""

nombre = input("Nombre: ").strip()
try:
    edad = int(input("Edad: "))
    if not nombre or edad < 0:
        raise ValueError
    print(f"Operador: {nombre.title()} | Edad: {edad}")
except ValueError:
    print("Datos inválidos")
