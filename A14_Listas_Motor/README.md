# Programación en Python: Listas: temperatura de un motor

Si recuerdan los vectores de C, para guardar seis lecturas teníamos que declarar el tamaño del arreglo. Una lista de Python puede crecer conforme van agregando elementos con `append()`. Por ahora vamos a recorrerla como lo hacíamos en C; ya después veremos que Python tiene `sum()` y `max()` para ahorrarnos unas líneas.

---

## Uso de listas

```python
lecturas = []
lecturas.append(10)
lecturas.append(20)
print(lecturas[0])  # 10
print(len(lecturas)) # 2
```

Los índices empiezan en cero. Si quieren la última casilla, `lecturas[-1]` les sirve. Si intentan entrar a una casilla que no existe, Python les marcará `IndexError`.

No inicialicen la temperatura máxima en cero si el sensor puede entregar temperaturas negativas: arranquen con la primera lectura real.

## Ejercicio

Se requiere registrar y analizar el comportamiento térmico de un motor eléctrico durante un turno. Guarda seis temperaturas, recorre la lista para obtener el promedio y la máxima absoluta. Muestra ambas con dos decimales.
