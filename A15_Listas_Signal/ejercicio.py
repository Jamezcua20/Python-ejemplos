"""
=== A15: FILTRO ULTRASÓNICO ===

Contexto: Ruido en un sensor de proximidad de una banda transportadora.

Tu misión (requerimientos técnicos):
Sustituye lecturas fuera del rango 0–100 cm por cero.
"""

signal = [10, -2, 45, 110, 60, 72, 100, 0]
for i, lectura in enumerate(signal):
    if not 0 <= lectura <= 100:
        signal[i] = 0
print(signal)
