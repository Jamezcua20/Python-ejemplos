# Programación en Python: Selector de modos (match / case)

Si recuerdan el `switch` de C, Python tiene algo que nos sirve de manera similar para este ejemplo: `match`. A partir de Python 3.10 lo pueden usar para seleccionar un bloque dependiendo del valor. No pongan `break` al final de cada `case`, aquí no necesitamos hacer eso. El `case _` les sirve como opción por defecto.

---

## Sintaxis

```python
match modo:
    case 0:
        print("Reposo")
    case 1:
        print("Manual")
    case _:
        print("Comando no reconocido")
```

Para estos ejemplos nos sirve como selector. Más adelante podrán usar `match` para reconocer patrones más complejos, pero no ocupamos meter eso aquí.

## Ejercicio

El panel de un robot dispone de tres modos: 0 = reposo, 1 = manual y 2 = automático. Imprime el modo correspondiente y contempla el caso en que se reciba un comando que no existe.
