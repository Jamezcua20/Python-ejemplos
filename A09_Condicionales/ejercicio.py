"""
=== CONDICIONALES: SISTEMA DE BECAS ===

Una universidad asigna 50% de beca con promedio de 9.5 a 10, sin importar ingresos. Para promedio de 8.5 hasta antes de 9.5 asigna 25% únicamente si los ingresos son menores a 1500. Los demás no reciben beca. Valida promedio de 0 a 10 e ingresos no negativos.
"""

# Ingreso de los datos del alumno
try:
    promedio = float(input("Ingresar promedio del alumno: "))
    ingresos = float(input("Ingresar ingresos de la familia: "))
except ValueError:
    print("Datos invalidos")
else:
    if not (0 <= promedio <= 10 and ingresos >= 0):
        print("Datos invalidos")
    elif promedio >= 9.5:
        print("Felicidades, es acreedor a una beca del 50%")
    elif promedio >= 8.5:
        if ingresos < 1500:
            print("Felicidades, es acreedor a una beca del 25%")
        else:
            print("No cumple con el rango de ingresos")
    else:
        print("Promedio insuficiente")
