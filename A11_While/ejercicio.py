"""
=== A11: BUCLE WHILE ===

Contexto: Llenado simulado de un tanque.

Tu misión (requerimientos técnicos):
Incrementa el nivel hasta alcanzar el punto de operación.
"""

nivel = 0
while nivel < 70:
    nivel = min(70, nivel + 15)
    print(f"Nivel: {nivel}%")
print("Válvula cerrada")
