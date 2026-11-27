# Programación en Python

Si ya revisaron los ejemplos que les dejé en C, aquí les dejo también el material de Python. La idea es que puedan comparar cómo se resuelven algunas de las cosas que estuvimos viendo, y de paso que tengan con qué repasar cuando lo ocupen.

OJO, no les estoy diciendo que dejen de programar en C para los micros. Python nos va a servir un buen para hacer pruebas desde la compu, procesar datos de sensores o trabajar con información que recibimos por algún protocolo de comunicación. Más adelante veremos las diferencias, sobre todo cuando lleguemos a las operaciones de bits y a los punteros (que aquí no vamos a utilizar como en C).

## Antes de comenzar

Instalen Python 3.10 o una versión posterior. No ocupan instalar librerías externas para estos ejemplos. Si abren la terminal dentro de la carpeta de una práctica, pueden ejecutar el archivo de esta forma:

```bash
python ejercicio.py
```

Si están en Windows y ese comando no funciona, intenten con `py ejercicio.py`; en algunos sistemas se utiliza `python3 ejercicio.py`.

Los README explican lo necesario para cada ejercicio. Los datos que utilizamos para sensores, servos y registros son simulados, no conecten hardware esperando que estos ejemplos controlen el micro directamente.

## Índice

| Módulo | Tema |
|---|---|
| A01 | [Hello World](A01_Hello/) |
| A02 | [Tipos de datos](A02_Tipos_Datos/) |
| A03 | [Entrada y salida](A03_Lectura_Datos/) |
| A04 | [Operaciones aritméticas](A04_Operaciones_Arit/) |
| A05 | [Datos y cadenas](A05_Lectura_Persona/) |
| A06 | [Raíces y potencias](A06_Raiz_Potencia/) |
| A07 | [Condicional if](A07_If/) |
| A08 | [Selector de modos](A08_Match/) |
| A09 | [Sistema de becas](A09_Condicionales/) |
| A10 | [Bucle for](A10_For/) |
| A11 | [Bucle while](A11_While/) |
| A12 | [Menú repetitivo](A12_Do_While/) |
| A13 | [Número secreto](A13_Aleatoriedad/) |
| A14 | [Temperatura de motor](A14_Listas_Motor/) |
| A15 | [Filtro ultrasónico](A15_Listas_Signal/) |
| A16 | [Inversión de trayectoria](A16_Listas_Servomotor/) |
| A17 | [Veronica](A17_Listas_Avengers/) |
| A18 | [Diagnóstico Mark 85](A18_Matrices_MARK_85/) |
| A19 | [Escudo de Wakanda](A19_Matrices_Wakanda/) |
| A20 | [Burbuja y media recortada](A20_Ordenamiento_Mk85/) |
| A21 | [Selección](A21_Ordenamiento_Seleccion/) |
| A22 | [Operadores bitwise](A22_Bitwise_Operators/) |
| A23 | [Máscaras básicas](A23_Bitwise_Exa1/) |
| A24 | [Campos de un registro](A24_Bitwise_Exa2/) |
| A25 | [Diagnóstico del Quinjet](A25_Bitwise_Quinjet/) |
| A26 | [Baticomputadora](A26_Bitwise_Baticomputadora/) |
| A27 | [Paridad impar](A27_Bitwise_RE4_Paridad/) |
| A28 | [Telemetría Hail Mary](A28_Bitwise_Hail_Mary/) |
| A29 | [Secuenciador Hail Mary](A29_Bitwise_Secuenciador/) |
| A30 | [Stark Omnibus](A30_Bitwise_Stark_Omnibus/) |
| A31 | [Protocolo de inversión](A31_Bitwise_Inversion/) |
| A32 | [Codificación XOR](A32_Bitwise_Hail_Mary_ENC/) |
| A33 | [Torre de Babel](A33_Bitwise_Torre_Babel/) |
| A34 | [Crossover de telemetría](A34_Bitwise_Crossover/) |
| A35 | [Referencias y mutabilidad](A35_Referencias/) |
| A36 | [Driver Cyberpunk](A36_Referencias_Cyberpunk/) |
| A37 | [Feed de datos](A37_Referencias_Feed/) |
| A38 | [Buffer de reproducción](A38_Buffers_Reproduccion/) |
| A39 | [Decodificación binaria](A39_Buffers_Decodificacion/) |
| A40 | [Parser de palabras Modbus simulado](A40_Buffers_Modbus/) |
| A41 | [Referencias anidadas](A41_Referencias_Anidadas/) |
| A42 | [Lectura por desplazamiento](A42_Buffers_Lectura/) |
| A43 | [Escritura binaria](A43_Buffers_Escritura/) |
| A44 | [Inversión in-place](A44_Buffers_Inversion/) |

---

Comiencen por donde ocupen repasar, pero si no recuerdan cómo se utilizan las listas y los ciclos, no tiene mucho sentido que se vayan directamente al parser de Modbus.

* **Mucho ánimo y éxito en lo que se viene muchachos.**

Nos estamos viendo.

Atte: Your Pal, The Mechanic.
