"""
=== A02: TIPOS DE DATOS ===

Contexto: Telemetría básica de un controlador.

Tu misión (requerimientos técnicos):
Declara enteros, flotantes, texto, booleanos y muestra sus tipos.
"""

edad = 24
adc = 4095
voltaje = 3.27
estado = True
nombre = "STM32"
for dato in (edad, adc, voltaje, estado, nombre):
    print(f"{dato!r}: {type(dato).__name__}")
