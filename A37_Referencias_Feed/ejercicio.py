"""
=== A37: FEED DE DATOS ===

Contexto: Una secuencia de lecturas alimenta un filtro.

Tu misión (requerimientos técnicos):
Recorre un iterable con un iterador y extrae datos de manera secuencial.
"""

feed = iter([12, 15, 18, 21])
print("Cabecera:", next(feed))
for muestra in feed:
    print("Muestra:", muestra)
