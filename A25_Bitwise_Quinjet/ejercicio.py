"""
=== A25: DIAGNÓSTICO DEL QUINJET ===

Contexto: Un registro codifica sensores y subsistemas de vuelo.

Tu misión (requerimientos técnicos):
Consulta dos banderas simultáneas, activa una y limpia otra.
"""

MOTOR, NAVEGACION, ALERTA = 1 << 0, 1 << 2, 1 << 7
estado = MOTOR | ALERTA
requeridos = MOTOR | NAVEGACION
print("Listo:", (estado & requeridos) == requeridos)
estado |= NAVEGACION
estado &= ~ALERTA
print(f"Estado: {estado:08b}")
