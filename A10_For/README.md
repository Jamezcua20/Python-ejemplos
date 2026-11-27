# Programación en Python: Ciclo for

En C normalmente escribíamos `for(int i=0;i<5;i++)`. En Python podemos conseguir algo parecido con `range(5)`. OJO, el último número de un `range` no se incluye. Si ocupan recorrer las posiciones del servo hasta 180 grados, incluyan ese valor ajustando el límite.

## Ejercicio

Simula la calibración de un servomotor. Recorre desde 0 hasta 180 grados en pasos de 30 e imprime cada posición que debería alcanzar. No estamos controlando físicamente ningún servo todavía.
