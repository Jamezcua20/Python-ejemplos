"""
=== A10: BUCLE FOR ===

Contexto: Secuencia de calibración de un servomotor.

Tu misión (requerimientos técnicos):
Recorre ángulos de 0 a 180 grados en pasos de 30.
"""

for angulo in range(0, 181, 30):
    print(f"Calibrando: {angulo}°")
