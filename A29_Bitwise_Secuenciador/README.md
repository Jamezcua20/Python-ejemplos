# Programación en Python: Hail Mary: secuenciador

Desplazar un registro a la izquierda no es lo mismo que rotarlo. En una rotación, el bit que iba a salir por la izquierda tiene que entrar por la derecha. Guarden ese dato antes de perderlo con la máscara de ocho bits. Esto les puede servir para simular una secuencia de LEDs.

## Ejercicio

El panel de indicadores de la Hail Mary utiliza un registro de ocho bits para representar una secuencia de encendido.

1. Inicializa registro = 0b10000001.
2. Antes de desplazar a la izquierda, guarda el estado del bit 7. Inserta ese bit en la casilla 0.
3. Realiza 8 rotaciones e imprime cada estado. Comprueba que regresa al patrón inicial.
