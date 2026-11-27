# Programación en Python: Buffer de reproducción: memoryview

Si ocupan almacenar bytes que después puedan modificar, `bytearray` les sirve mejor que `bytes`, porque este último es inmutable. Si sacan un segmento de un `bytearray` con corchetes, obtienen una copia; con `memoryview` pueden obtener una vista del mismo almacenamiento. Prueben qué sucede al modificar una posición de esa vista.

---

## Copia vs. vista

```python
datos = bytearray([1, 2, 3])
copia = datos[1:]
vista = memoryview(datos)[1:]
copia[0] = 8
vista[0] = 9
print(datos)  # bytearray(b'\x01\t\x03')
vista.release()
```

Mientras una vista esté activa, no intenten cambiar el tamaño del `bytearray`. Sí pueden modificar sus bytes existentes. Para mostrar los datos como números utilicen `list(datos)`.

## Ejercicio

Un búfer de reproducción contiene cinco bytes que pueden ser modificados.

1. Inicializa un bytearray con 10, 20, 30, 40 y 50.
2. Crea una memoryview que abarque los índices 1, 2 y 3.
3. Escribe 99 en la primera posición de la vista. Reporta el búfer original para comprobar la modificación.
4. Libera la vista.
