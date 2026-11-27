# Ciclo while
# Simula el llenado de un tanque inicialmente vacío. En cada iteración aumenta el nivel hasta 15 puntos porcentuales, sin superar el objetivo de 70%. Al alcanzar el objetivo imprime que la válvula se cerró.

# Simulamos el nivel, no estamos accionando una valvula real
nivel = 0
while nivel < 70:
    nivel = min(70, nivel + 15)
    print(f"Nivel: {nivel}%")
print("Válvula cerrada")
