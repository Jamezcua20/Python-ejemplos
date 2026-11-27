# Programación en Python: Baticomputadora: banco de sensores

No siempre vamos a saber qué bit se necesita encender cuando escribimos el código. Si el operador selecciona un canal, podemos desplazar un 1 tantas casillas como indique esa selección. Para recorrer los sensores basta con repetir esa misma operación del bit 0 al 7.

## Ejercicio

La Baticomputadora monitorea ocho sensores utilizando un solo registro.

1. Inicializa registro = 0b00101101.
2. Genera una máscara dinámica para encender el canal 6. Apaga el canal 2.
3. Recorre los bits del 0 al 7 y reporta los canales que quedaron activos.
