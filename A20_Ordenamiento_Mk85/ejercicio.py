"""
=== A20: BURBUJA Y MEDIA RECORTADA ===

Contexto: Lecturas de presión ruidosas de un estabilizador.

Tu misión (requerimientos técnicos):
Ordena cinco lecturas con burbuja y promedia las tres centrales.
"""

presiones = [12.0, 11.8, 90.0, 12.2, 1.0]
for fin in range(len(presiones)-1, 0, -1):
    for i in range(fin):
        if presiones[i] > presiones[i+1]:
            presiones[i], presiones[i+1] = presiones[i+1], presiones[i]
centrales = presiones[1:-1]
print(presiones)
print(f"Media recortada: {sum(centrales)/len(centrales):.2f} MPa")
