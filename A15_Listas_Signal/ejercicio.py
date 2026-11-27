"""
=== LISTAS: FILTRO DE SEÑAL ULTRASÓNICA ===

Un sensor ultrasónico de una banda transportadora entrega ocho lecturas. Recorre las ocho posiciones y sustituye por cero cualquier dato menor a 0 o mayor a 100 cm. Imprime la lista ya corregida.
"""

# Lecturas de prueba, modificamos las casillas de la misma lista
signal = [10, -2, 45, 110, 60, 72, 100, 0]
for i, lectura in enumerate(signal):
    if not 0 <= lectura <= 100:
        signal[i] = 0
print(signal)
