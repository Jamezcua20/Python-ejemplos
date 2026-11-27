# Selector de modos (match / case)
# El panel de un robot dispone de tres modos: 0 = reposo, 1 = manual y 2 = automático. Imprime el modo correspondiente y contempla el caso en que se reciba un comando que no existe.

# Selector de modos (equivalente al switch para este ejemplo)
modo = 2
match modo:
    case 0:
        print("Reposo")
    case 1:
        print("Manual")
    case 2:
        print("Automático")
    case _:
        print("Modo inválido")
