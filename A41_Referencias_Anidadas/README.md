# Programación en Python: Referencias anidadas: copias

Aquí es donde se pueden llevar una sorpresa con `copy()`. Si el objeto que copian contiene otras listas, una copia superficial conserva referencias a esas listas. Imaginen que duplican la lista de equipos de un laboratorio, pero los dos inventarios siguen apuntando a los mismos equipos. Si de verdad ocupan una copia independiente de todo el contenido, revisen `deepcopy()`.

## Ejercicio

Una configuración contiene una lista interna de canales que puede terminar compartida entre distintas copias.

1. Declara un diccionario con la lista de canales [1, 2, 3].
2. Realiza una copia superficial y una copia profunda.
3. Modifica el primer canal a través de la copia superficial. Imprime las tres configuraciones y comprueba que la copia profunda no cambió.
