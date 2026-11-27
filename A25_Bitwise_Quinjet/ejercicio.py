""" =====================================================================
   DIAGNÓSTICO DEL QUINJET
   =====================================================================
   Contexto: El Quinjet cuenta con un registro de estado de 1 byte para
   realizar el diagnóstico de sus subsistemas.

   Tu Misión (Requerimientos Técnicos):
   1. Mapa del registro: bit 0 = motor, bit 2 = navegación, bit 7 =
      alerta.
   2. Inicializa motor y alerta activos. Verifica si motor Y navegación
      están encendidos al mismo tiempo.
   3. Activa navegación y limpia la alerta sin modificar los demás bits.
   4. Imprime el estado final.
   =====================================================================
"""

# Máscaras de estado de cada subsistema
MOTOR, NAVEGACION, ALERTA = 1 << 0, 1 << 2, 1 << 7
estado = MOTOR | ALERTA
requeridos = MOTOR | NAVEGACION
print("Listo:", (estado & requeridos) == requeridos)
estado |= NAVEGACION
estado &= ~ALERTA
print(f"Estado: {estado:08b}")
