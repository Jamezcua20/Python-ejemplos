""" =====================================================================
   FEED DE DATOS: ITERADORES
   =====================================================================
   Contexto: El sistema de adquisición recibe cuatro lecturas
   consecutivas. La primera se utilizará como cabecera de prueba.

   Tu Misión (Requerimientos Técnicos):
   1. Crea un iterador a partir de las cuatro lecturas.
   2. Utiliza next() para extraer la primera muestra.
   3. Recorre el resto del iterador sin volver a inicializarlo.
   =====================================================================
"""

# next() consume la primera muestra y avanza el iterador
feed = iter([12, 15, 18, 21])
print("Cabecera:", next(feed))
for muestra in feed:
    print("Muestra:", muestra)
