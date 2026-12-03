# PROYECTO-ICCP
Aplicación modular de consola desarrollada en Python para el análisis y transformación de archivos de texto (`.txt`). Proyecto realizado para la asignatura **Introducción a las Ciencias de la Computación y Programación** de la Universidad Nacional de Colombia.

## Funcionalidades

El programa cuenta con un menú interactivo que permite ejecutar las siguientes operaciones sobre un archivo `.txt`:

* **Frecuencia de palabras:** cuenta las apariciones de cada palabra (ignorando mayúsculas y tildes) y muestra el *top* indicado por el usuario.
* **Detección de palíndromos:** identifica palabras que se leen igual al derecho y al revés sin repetir resultados.
* **Agrupación de anagramas:** detecta y agrupa las palabras del texto que son anagramas entre sí.
* **Búsqueda de posiciones:** localiza todas las apariciones de una palabra devolviendo su número de palabra y su índice de carácter en el texto.
* **Cifrado César:** cifra o descifra el texto respetando mayúsculas, minúsculas, espacios, signos de puntuación y la letra `ñ`.
* **Reemplazo de palabras:** sustituye palabras completas sin alterar subcadenas ni la puntuación original.
* **Estadísticas de puntuación:** contabiliza la aparición de signos de puntuación en el texto.
* **Extracción de números:** identifica y lista las secuencias numéricas presentes en el archivo.
* **Guardado de resultados:** permite exportar el texto modificado a un nuevo archivo `.txt` tras aplicar transformaciones.

├── main.py             # Punto de entrada y menú interactivo en consola
├── analisis.py         # Funciones de análisis de texto, frecuencias, palíndromos, anagramas y estadísticas
├── transformacion.py   # Funciones de cifrado César y reemplazo de palabras
├── utilidades.py       # Lectura/escritura de archivos .txt en UTF-8 y limpieza de texto
├── texto_prueba.txt    # Archivo de texto de ejemplo para pruebas
└── README.md           # Documentación del repositorio

#Para ejecutar el programa ejecutar el archivo main 


