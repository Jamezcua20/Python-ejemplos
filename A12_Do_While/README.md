# Programación en Python: Menús repetitivos (equivalente a do-while)

En C tenemos el `do-while`, que nos asegura que el bloque se ejecute al menos una vez. Python no tiene esa estructura como tal. Lo podemos simular con un `while True` y revisar la condición de salida dentro del ciclo. No dejen el `break` fuera del condicional porque su menú se cerraría después de una sola vuelta.

## Ejercicio

Desarrolla el menú de diagnóstico de la Baticomputadora. La opción 1 muestra el diagnóstico; la opción 0 termina el programa. Cualquier otra opción muestra un error y vuelve a solicitar un comando.
