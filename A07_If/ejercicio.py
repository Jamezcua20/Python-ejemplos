# Estructuras condicionales (if / else)
# Simula el monitoreo de temperatura de un equipo. Si llega a 100 °C o más, muestra estado crítico; si llega a 80 °C sin alcanzar 100 °C, muestra alerta. En cualquier otro caso indica operación normal.

# Comenzamos por la condición de mayor temperatura
temperatura = 85.0
if temperatura >= 100:
    print("CRÍTICO")
elif temperatura >= 80:
    print("ALERTA")
else:
    print("NORMAL")
