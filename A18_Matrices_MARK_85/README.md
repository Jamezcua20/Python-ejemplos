# Programación en Python: Matrices: diagnóstico Mark LXXXV

Imaginen el panel térmico como una cuadrícula de filas y columnas. En Python vamos a usar una lista que guarda otras listas. Para entrar a una casilla escribimos `armadura[fila][columna]`. Cuidado al crear una matriz con `[[0]*4]*4`: todas las filas terminan haciendo referencia a la misma lista.

---

## Crear una matriz

```python
panel = []
for fila in range(4):
    panel.append([0] * 4)

panel[0][0] = 100
```

Cada vuelta construye una lista independiente. Si utilizan `[[0]*4]*4`, al cambiar una de las filas van a ver cambios en las demás. Para recorrer la matriz usen dos ciclos, uno para las filas y otro para las columnas.

## Ejercicio

F.R.I.D.A.Y. recibe los datos de temperatura de los nodos del panel térmico de la armadura Mark 85.

1. Declara una matriz de 4 filas y 4 columnas con lecturas de temperatura.
2. Cuenta los nodos individuales que superen los 200 °C.
3. Protocolo de pérdida de línea: si los 4 nodos de una fila superan 200 °C, registra la fila como crítica.
4. Imprime la cuadrícula y el diagnóstico del Reactor Arc simulado.
