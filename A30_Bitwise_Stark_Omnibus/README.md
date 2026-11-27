# Programación en Python: Stark Industries: Omnibus

Ahora vamos a meter más de dos campos en una misma palabra. Les recomiendo dibujar primero las 16 casillas en una hoja y separar qué bits pertenecen a cada dato. Si se equivocan por una casilla al hacer el shift, pueden alterar otro campo sin darse cuenta.

## Ejercicio

Industrias Stark dispone de una palabra de 16 bits para identificar un dispositivo y reportar su estado.

1. Mapa: bits 15-12 = identificador 3, bits 11-4 = valor 175, bits 3-0 = banderas 5.
2. Construye la palabra usando desplazamientos y OR.
3. Aísla cada campo mediante máscaras y desplazamientos. Imprime los resultados.
