"""
=== A03: ENTRADA Y SALIDA ===

Contexto: Panel de adquisición de datos de sensores.

Tu misión (requerimientos técnicos):
Solicita un valor ADC, voltaje y estado; valida el rango y muestra los resultados.
"""

try:
    adc = int(input("ADC (0-4095): "))
    voltaje = float(input("Voltaje: "))
    estado = input("Habilitado (s/n): ").strip().lower()
    if not 0 <= adc <= 4095 or estado not in ("s", "n"):
        raise ValueError("Entrada fuera de rango")
    print(f"ADC={adc}, V={voltaje:.2f}, activo={estado == 's'}")
except ValueError as error:
    print(f"Entrada inválida: {error}")
