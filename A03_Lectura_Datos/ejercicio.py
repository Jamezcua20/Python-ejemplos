# Entrada y salida de datos
# Solicita una lectura ADC de 12 bits (0 a 4095), un voltaje y el estado del sistema (s/n). Convierte los datos a su tipo correspondiente y muestra el voltaje con dos decimales. Si la lectura o el estado no son válidos, avisa al operador.

# Lectura de datos: input() siempre devuelve texto
try:
    adc = int(input("ADC (0-4095): "))
    voltaje = float(input("Voltaje: "))
    estado = input("Habilitado (s/n): ").strip().lower()
    if not 0 <= adc <= 4095 or estado not in ("s", "n"):
        raise ValueError("Entrada fuera de rango")
    print(f"ADC={adc}, V={voltaje:.2f}, activo={estado == 's'}")
except ValueError as error:
    print(f"Entrada inválida: {error}")
