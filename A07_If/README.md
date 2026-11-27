# Programación en Python: Estructuras condicionales (if / else)

En C usábamos llaves para indicarle al compilador qué instrucciones pertenecían al `if`. En Python las llaves no van, pero sí deben cuidar la indentación. Si dejan el `print()` fuera del bloque, lo van a ejecutar aunque la condición no se cumpla. El `else if` que ya conocen aquí se escribe `elif`.

---

## La sintaxis

```python
if temperatura >= 100:
    print("CRITICO")
elif temperatura >= 80:
    print("ALERTA")
else:
    print("NORMAL")
```

La primera condición verdadera es la que se ejecuta. Si ponemos la condición de 80 antes que la de 100, una temperatura de 110 entraría en alerta y nunca llegaría al caso crítico.

## Operadores lógicos

En lugar de `&&`, `||` y `!`, aquí utilizamos `and`, `or` y `not`. El `==` sigue siendo comparación. Para preguntar si un número está dentro de un rango pueden incluso escribir `0 <= nivel <= 100`.

```text
===================================================================
* a == b   ¿Son iguales?
* a != b   ¿Son distintos?
* a > b    ¿a es mayor que b?
* a >= b   ¿a es mayor o igual que b?
* a < b    ¿a es menor que b?
* a <= b   ¿a es menor o igual que b?
===================================================================
```

Usen cuatro espacios para los bloques y no mezclen tabuladores con espacios.

## Ejercicio

Simula el monitoreo de temperatura de un equipo. Si llega a 100 °C o más, muestra estado crítico; si llega a 80 °C sin alcanzar 100 °C, muestra alerta. En cualquier otro caso indica operación normal.

**Pd:** Si tienen dudas me avisan muchachos.
