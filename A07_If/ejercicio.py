"""
=== A07: CONDICIONAL IF ===

Contexto: Sistema de protección térmica.

Tu misión (requerimientos técnicos):
Clasifica temperatura en normal, alerta o crítica.
"""

temperatura = 85.0
if temperatura >= 100:
    print("CRÍTICO")
elif temperatura >= 80:
    print("ALERTA")
else:
    print("NORMAL")
