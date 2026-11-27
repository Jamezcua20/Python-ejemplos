"""
=== A09: SISTEMA DE BECAS ===

Contexto: Clasificación de estudiantes por promedio e ingresos.

Tu misión (requerimientos técnicos):
Asigna 50% desde 9.5, 25% desde 8.5 con ingresos menores a 1500 y ninguna en otro caso.
"""

promedio, ingresos = 9.45, 1200.0
if not 0 <= promedio <= 10 or ingresos < 0:
    print("Datos inválidos")
elif promedio >= 9.5:
    print("Beca: 50%")
elif promedio >= 8.5 and ingresos < 1500:
    print("Beca: 25%")
else:
    print("Sin beca")
