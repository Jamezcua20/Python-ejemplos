# Lectura de datos y cadenas
# Pide el nombre y edad de una persona, valida que el nombre no esté vacío y la edad no sea negativa. Imprime ambos datos en una ficha de registro usando una f-string.

# Lectura de datos del operador
nombre = input("Nombre: ").strip()
try:
    edad = int(input("Edad: "))
    if not nombre or edad < 0:
        raise ValueError
    print(f"Operador: {nombre.title()} | Edad: {edad}")
except ValueError:
    print("Datos inválidos")
