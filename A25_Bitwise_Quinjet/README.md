# Programación en Python: Diagnóstico del Quinjet

Si en un `if` ponen nada más `estado & mascara`, les va a dar verdadero con que uno de los bits esté encendido. En este caso ocupamos que estén los dos. Comparen el resultado del AND con la máscara completa. Es un detalle pequeño pero cambia por completo lo que están validando.

## Ejercicio

El Quinjet cuenta con un registro de estado de 1 byte para realizar el diagnóstico de sus subsistemas.

1. Mapa del registro: bit 0 = motor, bit 2 = navegación, bit 7 = alerta.
2. Inicializa motor y alerta activos. Verifica si motor Y navegación están encendidos al mismo tiempo.
3. Activa navegación y limpia la alerta sin modificar los demás bits.
4. Imprime el estado final.
