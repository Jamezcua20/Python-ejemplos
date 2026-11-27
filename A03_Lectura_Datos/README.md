# Programación en Python: Entrada y salida de datos

Si en C usábamos `scanf` para recibir datos, aquí usamos `input()`. Hay un detalle que les va a ahorrar un buen de problemas: todo lo que escriban en la terminal llega como texto. Si ocupan hacer operaciones matemáticas, conviertan ese texto con `int()` o `float()`. Si escriben una letra donde se espera un número, la conversión puede fallar. No se espanten con el `try` que viene abajo; por ahora véanlo como una forma de evitar que se cierre su programa cuando meten un dato mal.

---

## Conversión de datos

```python
edad = int(input("Edad: "))
voltaje = float(input("Voltaje: "))
comando = input("Comando: ")
```

Si el usuario mete `3.5` al solicitar un entero, `int()` sobre ese texto genera un `ValueError`. Podemos capturarlo para mostrar un aviso. Tampoco usen `bool(input())` para leer 0 o 1: cualquier texto no vacío, incluyendo `"0"`, se considera verdadero.

## RESUMEN

```text
* Texto:    input("Mensaje: ")
* Entero:   int(input("Mensaje: "))
* Decimal:  float(input("Mensaje: "))
* Booleano: estado == "s"  (después de validar s/n)
```

## Ejercicio

Solicita una lectura ADC de 12 bits (0 a 4095), un voltaje y el estado del sistema (s/n). Convierte los datos a su tipo correspondiente y muestra el voltaje con dos decimales. Si la lectura o el estado no son válidos, avisa al operador.

**Pd:** Si tienen dudas me avisan muchachos.
