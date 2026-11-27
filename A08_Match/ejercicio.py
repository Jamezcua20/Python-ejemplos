"""
=== A08: SELECTOR DE MODOS ===

Contexto: Panel de control de un robot.

Tu misión (requerimientos técnicos):
Selecciona un modo mediante match/case e incluye un caso inválido.
"""

modo = 2
match modo:
    case 0:
        print("Reposo")
    case 1:
        print("Manual")
    case 2:
        print("Automático")
    case _:
        print("Modo inválido")
