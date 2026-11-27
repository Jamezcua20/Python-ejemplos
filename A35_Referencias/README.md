# Programación en Python: Referencias y mutabilidad

Si recuerdan el hotel que utilizamos para explicar punteros en C, aquí nos sirve con un pequeño cambio. Un nombre de Python no es una caja que contiene directamente el dato: es más bien una etiqueta que hace referencia a un objeto. Podemos ponerle dos etiquetas al mismo objeto. Si el objeto es una lista, modificarla usando una de ellas afecta lo que vemos desde la otra.

---

## ¿Qué pasa cuando asignamos una lista?

```python
original = [10, 20, 30]
otro = original
otro[0] = 99
print(original)  # [99, 20, 30]
```

No creamos una segunda lista, sólo otro nombre para la misma. Si queremos una lista independiente podemos usar `original.copy()` (más adelante les explico qué pasa si hay objetos anidados).

En cambio, los enteros son inmutables:

```python
x = 10
y = x
y += 1
print(x, y)  # 10 11
```

Al sumar uno, `y` se vuelve a asociar con otro entero. No se modifica el objeto original.

## ¿Y los punteros de C?

En Python normal no tenemos aritmética de punteros ni un operador `*` para desreferenciar direcciones. `id()` identifica un objeto mientras existe, pero no lo utilicen como una dirección física que puedan manipular. Para trabajar con bytes veremos `bytearray`, `memoryview` y `struct` en los ejercicios siguientes.

## En resumen...

* `a = b` asocia ambos nombres con el mismo objeto.
* `a is b` revisa si son el mismo objeto.
* `a == b` compara sus valores según el tipo.
* `b.copy()` crea una copia superficial cuando el objeto la admite.

Cuando pasamos una lista a una función, podemos modificar su contenido. Si reasignamos el parámetro a otra lista, el nombre de afuera no cambia. No es exactamente lo mismo que pasar un puntero de C.

## Ejercicio

Crea una lista, asígnala a un segundo nombre y crea una copia aparte. Modifica la primera posición mediante el segundo nombre y compara los tres resultados. Repite una asignación con enteros para contrastar el comportamiento.

**Pd:** Si tienen dudas me avisan muchachos.
