# Operaciones aritméticas
# Calcula la corriente y potencia disipadas por una resistencia de 100 ohms conectada a 12 V. Utiliza la ley de Ohm y muestra los resultados con unidades. No realices la división si la resistencia es menor o igual a cero.

# Ley de Ohm (no podemos dividir entre cero)
voltaje = 12.0
resistencia = 100.0
if resistencia > 0:
    corriente = voltaje / resistencia
    potencia = voltaje * corriente
    print(f"I = {corriente:.3f} A | P = {potencia:.2f} W")
else:
    print("Resistencia inválida")
