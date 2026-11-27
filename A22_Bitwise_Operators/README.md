# Programación en Python: Operaciones bitwise

Si ya revisaron las operaciones de bits de C, realmente no debería de costarles mucho entender este segmento. Los operadores son prácticamente los mismos. Lo que cambia es que un `int` de Python no tiene un ancho fijo de 8, 16 o 32 bits. Si necesitamos simular un registro de un microcontrolador debemos limitar el resultado con una máscara.

---

## ¿Qué pasa con el tamaño del registro?

Supongan que tienen un registro de ocho interruptores, todos encendidos. En C si suman uno a un `uint8_t` con valor 255 el resultado termina en cero. En Python el entero puede crecer:

```python
registro = 0xFF
registro += 1
print(registro)  # 256
registro &= 0xFF
print(registro)  # 0
```

Si quieren verlo en binario:

```text
  1 0000 0000  (256)
& 0 1111 1111  (255)
-------------------
  0 0000 0000  (0)
```

OJO, esto no hace que el entero de Python ocupe físicamente un byte; solamente conserva el valor de los ocho bits inferiores.

## ¿Cómo usamos las máscaras?

Imaginen que tienen una hoja de papel con agujeros sobre un tablero de interruptores. Si queremos encender la casilla 3 sin alterar las demás, hacemos una máscara con un 1 en esa posición.

```text
  1 0 0 0 0 0 0 0
| 0 0 0 0 1 0 0 0
-----------------
  1 0 0 0 1 0 0 0
```

Con `1 << 3` generamos esa máscara sin escribirla a mano. Con `&` podemos leer la casilla, con `& ~` apagarla y con `^` invertirla.

Hay otra diferencia importante: `~0` en Python da -1, no 255. Si buscan el complemento de ocho bits, escriban `(~registro) & 0xFF`.

## RESUMEN

Aquí tienen el acordeón por si ya se les olvidó lo que vimos en C.

```text
===================================================================
* ENCENDER:                 registro |= (1 << X)
* APAGAR:                   registro &= ~(1 << X)
* LEER:                     if registro & (1 << X):
* INVERTIR / TOGGLE:         registro ^= (1 << X)
* CONSERVAR 8 BITS:          registro &= 0xFF
* IMPRIMIR BINARIO:          print(f"{registro:08b}")
===================================================================
```

El `>>` mueve los bits a la derecha (para enteros no negativos equivale a dividir entre potencias de dos y descartar el residuo). `<<` mueve los bits a la izquierda. No confundan la dirección.

## Ejercicio

Utiliza dos valores de ocho bits para mostrar el resultado de AND, OR, XOR, NOT y los desplazamientos. Imprime cada resultado en binario y hexadecimal. Para las operaciones que puedan exceder ocho bits, conserva sólo los ocho inferiores.

**Pd:** Si tienen dudas me avisan muchachos.
