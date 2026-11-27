# Programación en Python: Entendiendo los tipos de datos

Si vienen de C, probablemente lo primero que se les haga raro es que no ponemos `int`, `float` o `uint8_t` antes de cada variable. Python asocia los nombres con objetos que ya tienen un tipo. Si quieren saber cuál les quedó, utilicen `type()`. En micros importa mucho el tamaño de los registros; aquí no asuman que una variable vale un byte nomás porque guarda el número 255.

---

## ¿Entonces qué tipos de datos vamos a usar?

| Tipo | Ejemplo | Para qué nos sirve |
|---|---|---|
| `int` | `adc = 4095` | Contadores, registros simulados |
| `float` | `voltaje = 3.27` | Medidas con decimales |
| `bool` | `activo = True` | Banderas y estados |
| `str` | `comando = "START"` | Texto y comandos |
| `list` | `lecturas = [1, 2, 3]` | Varios valores juntos |

No les estoy poniendo los bytes de cada tipo como en C porque aquí el tamaño depende de la implementación y del objeto. Un `float` de CPython normalmente usa precisión doble para el valor, pero el objeto ocupa memoria adicional.

## Recomendaciones

_1. El desbordamiento_

En C un `uint8_t` con valor de 255 vuelve a 0 cuando le suman uno. Aquí no sucede automáticamente:

```python
registro = 255
registro += 1
print(registro)  # 256
```

Más adelante veremos cómo limitar el resultado a ocho bits con una máscara.

_2. Los booleanos_

Se escriben `True` y `False`, con la primera letra en mayúscula. No se les ocurra poner `true` pensando que estamos en C.

_3. El tipo de dato_

```python
lectura = "512"
print(type(lectura))  # str
lectura = int(lectura)
print(type(lectura))  # int
```

La primera variable representa texto, no el número 512. Con esto podemos pasar al siguiente ejemplo.

## Ejercicio

Declara la edad de un operador, una lectura ADC, el voltaje de un sensor, una bandera y el nombre del micro. Imprime cada valor y el tipo de dato que Python le asignó.

**Pd:** Si tienen dudas me avisan muchachos.
