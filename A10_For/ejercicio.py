# Ciclo for
# Simula la calibración de un servomotor. Recorre desde 0 hasta 180 grados en pasos de 30 e imprime cada posición que debería alcanzar. No estamos controlando físicamente ningún servo todavía.

# El 181 no se incluye en el range, llegamos hasta 180
for angulo in range(0, 181, 30):
    print(f"Calibrando: {angulo}°")
