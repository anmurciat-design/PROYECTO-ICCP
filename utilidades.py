#    Nos apoyamos en el uso de la IA para las funciones leer archivo y guardar archivo, ya que se desconoce como realizar estas funciones 
import os
# se importa la librería os para poder usar la función isfile que verifica si un archivo existe o no.
def leer_archivo(ruta: str):
    #Lee un archivo .txt y devuelve una cadena.
    #Se usa os.path.isfile para verfificar que exista el archivo
    # Si el archivo no existe, devuelve una cadena vacía.
    #Se usa with open para abrir el archivo y cerrarlo automáticamente al terminar de leerlo.
    #Se codifica en utf-8 para que admita la "ñ" y otros caracteres especiales.
    #"r" indica que se abre el archivo en modo lectura.
    if os.path.isfile(ruta):
        with open(ruta, "r", encoding="utf-8") as archivo:
            return archivo.read()
    return ""

def guardar_archivo(ruta: str, contenido: str):
    #Guarda una cadena en un archivo .txt. Retorna True si tuvo éxito.
    #Se usa with open para abrir el archivo y cerrarlo automáticamente al terminar de escribirlo.
    #"w" indica que se abre el archivo en modo escritura.
    # Se codifica en utf-8 para que admita la "ñ" y otros caracteres especiales.
    #Se usa try-except para capturar errores de escritura en el archivo.
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)
        return True
    except OSError:
        return False

def limpiar_palabra(palabra: str):
    #Convierte a minúsculas, quita tildes y elimina signos de puntuación una cadena que reciba.
    palabra = palabra.lower()
    tildes = "áéíóúü"
    sin_tildes = "aeiouu"
    limpia = ""

    #Se usa un bucle for para recorrer cada caracter de la cadena y verificar si es una letra o un signo de puntuación.
    #Si tiene tilde, se reemplaza por la letra correspondiente sin tilde. Si es una letra, se agrega a la cadena limpia. Si es un signo de puntuación, se ignora.

    for i in palabra:
        if i in tildes:
            indice = tildes.index(i)
            limpia += sin_tildes[indice]
        elif i.isalpha():
            limpia += i

    return limpia

def extraer_palabras(texto: str):
    #Devuelve una lista con todas las palabras limpias del texto.
    #Usa la función anterior limpiar_palabra para limpiar cada palabra del texto.
    #Se usa split para separar el texto en palabras y se recorre cada palabra con un bucle for.
    #Si la palabra resulta sin texto limpio, no se agrega a la lista final.
    palabras_crudas = texto.split()
    palabras_limpias = []

    for palabra in palabras_crudas:
        limpia = limpiar_palabra(palabra)
        if limpia != "":
            palabras_limpias.append(limpia)

    return palabras_limpias
