"""
=== A36: DRIVER CYBERPUNK ===

Contexto: Un controlador modifica la configuración compartida de un sensor.

Tu misión (requerimientos técnicos):
Pasa un diccionario a una función y modifica un campo sin duplicar el objeto.
"""

def configurar(driver, ganancia):
    driver["ganancia"] = ganancia
    driver["activo"] = True

sensor = {"ganancia": 1, "activo": False}
configurar(sensor, 4)
print(sensor)
