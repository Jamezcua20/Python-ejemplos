# Programación en Python: Protocolo de inversión

No confundan invertir los bits con utilizar NOT. El NOT cambia ceros por unos; aquí queremos que el bit 7 termine en el 0, el 6 en el 1 y así sucesivamente. Para hacerlo necesitamos sacar cada bit de su posición y llevarlo a la que le corresponde.

## Ejercicio

La terminal recibe un byte de prueba cuyo orden de bits debe invertirse para su interpretación.

1. Declara el dato 0x96.
2. Diseña una función que lea cada bit y lo coloque en la posición contraria (7-i). No utilices NOT para invertir las posiciones.
3. Aplica la función 2 veces y verifica que recuperas el dato original.
