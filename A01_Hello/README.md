# Programación en Python: Primeros pasos

Si recuerdan lo primero que les dejaron hacer en programación básica, seguramente fue imprimir un Hello World. Bueno, aquí vamos a hacer lo mismo, pero para hacerlo en Python no ocupamos incluir una librería ni declarar un main. Basta con que escriban `print()` y le pasen lo que quieran mandar a la terminal. OJO, no confundan que no ocupemos escribir un main con que Python no pueda tener funciones. Eso lo veremos cuando sea necesario.

---

## Nuestra herramienta principal: `print()`

A diferencia de `printf`, `print` agrega por defecto un salto de línea al terminar. Si quieren imprimir dos datos juntos, pueden separarlos con una coma. Si necesitan cambiar el salto de línea, usen `end`.

```python
voltaje = 3.2745
print("Voltaje:", voltaje)
print(f"Voltaje: {voltaje:.2f} V")
```

En el segundo ejemplo la `f` nos permite meter variables dentro del texto usando llaves. El `.2f` cumple una función similar al `%.2f` que vimos en C. No modifica el valor de la variable, solamente cómo se imprime.

## RESUMEN DE IMPRESIÓN

```text
===================================================================
* Imprimir texto:          print("Sistema activo")
* Imprimir una variable:    print(voltaje)
* Dos decimales:            print(f"{voltaje:.2f}")
* Registro hexadecimal:     print(f"0x{registro:02X}")
* Registro binario:         print(f"{registro:08b}")
===================================================================
```

Si les marca que `python` no existe, revisen primero la instalación. En Windows también pueden intentar con `py --version`. No tiene mucho sentido que le muevan al código si el intérprete ni siquiera está arrancando.

## Ejercicio

Imprimir un mensaje en la terminal para comprobar que Python quedó instalado correctamente.

**Pd:** Si tienen dudas me avisan muchachos.
