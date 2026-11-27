""" =====================================================================
   DRIVER CYBERPUNK: CONFIGURACIÓN COMPARTIDA
   =====================================================================
   Contexto: Un controlador simulado de un brazo robótico guarda el estado
   de su configuración en un diccionario.

   Tu Misión (Requerimientos Técnicos):
   1. Declara un diccionario con ganancia = 1 y activo = False.
   2. Diseña una función que reciba el diccionario y cambie ganancia a 4 y
      activo a True. [PROHIBIDO]: crear una copia del diccionario para
      hacer la modificación.
   3. Imprime los datos fuera de la función.
   =====================================================================
"""

# Modificamos el contenido del diccionario desde la función
def configurar(driver, ganancia):
    driver["ganancia"] = ganancia
    driver["activo"] = True

sensor = {"ganancia": 1, "activo": False}
configurar(sensor, 4)
print(sensor)
