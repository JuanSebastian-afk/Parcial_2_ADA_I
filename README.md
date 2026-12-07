# Parcial_2_ADA_I

Segundo parcial de Análisis y Diseño de Algoritmos I — ejercicios prácticos de HackerRank.

## Clonar el repositorio

```bash
git clone https://github.com/JuanSebastian-afk/Parcial_2_ADA_I.git
cd Parcial_2_ADA_I
```

Si ya tienes una copia local, entra a la carpeta del repositorio.

## 1. Jesse and Cookies — Python

- **Categoría:** Heap (montones).
- **Ejercicio:** [Jesse and Cookies en HackerRank](https://www.hackerrank.com/challenges/jesse-and-cookies/problem).
- **Archivo:** [jesse_and_cookies.py](jesse_and_cookies.py).

### Requisitos

Python 3. No se necesitan dependencias externas: `heapq` y `os` pertenecen a la biblioteca estándar de Python.

### Ejecución local

Desde la raíz del repositorio, ejecuta:

```bash
python3 jesse_and_cookies.py
```

En Windows, si `python3` no está disponible, utiliza:

```powershell
py -3 jesse_and_cookies.py
```

Introduce las dos líneas de datos y presiona Enter después de cada una.

### Formato de entrada

- Primera línea: dos enteros `n` y `k`, correspondientes a la cantidad de galletas y la dulzura mínima requerida.
- Segunda línea: los `n` valores de dulzura, separados por espacios.

**Ejemplo de entrada:**

```text
6 7
1 2 3 9 10 12
```

**Salida esperada:**

```text
2
```

El programa devuelve la cantidad de combinaciones necesarias para alcanzar la dulzura mínima, o `-1` si no es posible.

### Ejecución en HackerRank

Selecciona Python 3 y utiliza el código del archivo. El programa escribe en la salida estándar al ejecutarse localmente y en el archivo indicado por `OUTPUT_PATH` cuando HackerRank proporciona esa variable de entorno. En ambos casos lee los datos una sola vez.

## 2. Binary Search Tree: Insertion — C++

- **Categoría:** Trees (árboles binarios de búsqueda).
- **Ejercicio:** [Binary Search Tree: Insertion en HackerRank](https://www.hackerrank.com/challenges/binary-search-tree-insertion/problem).
- **Archivo:** [bst_insertion.cpp](bst_insertion.cpp).

### Requisitos

Un compilador de C++ (por ejemplo `g++`). No se necesitan dependencias externas.

### Compilación y ejecución local

Desde la raíz del repositorio, ejecuta:

```bash
g++ -o bst_insertion bst_insertion.cpp
./bst_insertion
```

En Windows (PowerShell, con MinGW instalado):

```powershell
g++ -o bst_insertion.exe bst_insertion.cpp
.\bst_insertion.exe
```

Introduce las dos líneas de datos y presiona Enter después de cada una.

### Formato de entrada

- Primera línea: un entero `t`, la cantidad de valores a insertar.
- Segunda línea: los `t` valores, separados por espacios, en el orden en que se insertan.

**Ejemplo de entrada:**

```text
6
4 2 3 1 7 6
```

**Salida esperada:**

```text
4 2 1 3 7 6
```

El programa inserta los valores en el árbol binario de búsqueda y muestra su recorrido en preorden.

### Ejecución en HackerRank

Selecciona C++ y completa la función `insert` de la clase `Solution` con el código del archivo.

## Videos de sustentación

[Carpeta de Google Drive con los videos](https://drive.google.com/drive/folders/1yNpAXf5VhE2Ys0EPUAX7Gox2zJ2zGOTA)
