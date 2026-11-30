from utilidades import limpiar_palabra

def cifrado_cesar(texto: str, desplazamiento: int):
    #Aplica cifrado César distinguendo mayúsculas de minusculas. Respetando espacios y puntuación
    alfabeto_min = "abcdefghijklmnñopqrstuvwxyz"
    alfabeto_may = alfabeto_min.upper()
    total_letras = len(alfabeto_min)
    resultado = ""
    # Se usa un bucle for para recorrer cada caracter de la cadena y verificar si es una letra mayúscula o minúscula.
    # Si es una letra, se calcula su nuevo índice sumando el desplazamiento y se agrega a la cadena resultado. Si no es una letra, se agrega tal cual a la cadena resultado.
    # Se usa el operador módulo % para que el índice no se salga del rango del alfabeto. 
    for i in texto:
        if i in alfabeto_min:
            indice = (alfabeto_min.index(i) + desplazamiento) % total_letras
            resultado += alfabeto_min[indice]
        elif i in alfabeto_may:
            indice = (alfabeto_may.index(i) + desplazamiento) % total_letras
            resultado += alfabeto_may[indice]
        else:
            resultado += i

    return resultado

def reemplazar_palabra(texto: str, objetivo: str, reemplazo: str):
    #Reemplaza palabras completas sin alterar subcadenas ni la puntuación
    objetivo_limpio = limpiar_palabra(objetivo) #Se limpia la palabra objetivo para compararla con las palabras del texto sin importar mayúsculas, minúsculas o signos de puntuación.
    resultado = "" # Se inicializa una cadena vacía para ir construyendo el resultado final.
    palabra_actual = "" # Se inicializa una cadena vacía para ir construyendo la palabra actual mientras se recorre el texto, y una vez que se encuentra un signo de puntuación o espacio, se compara con la palabra objetivo y se agrega al resultado final.
# Se usa un bucle for para recorrer cada caracter del texto y verificar si es una letra o un signo de puntuación.
    for caracter in texto:
        if caracter.isalpha():
            palabra_actual += caracter
        else:
            if palabra_actual != "":
                if limpiar_palabra(palabra_actual) == objetivo_limpio:
                    resultado += reemplazo
                else:
                    resultado += palabra_actual
                palabra_actual = ""
            resultado += caracter

    # Procesar la última palabra si el texto no termina en signo o espacio (Agregar la última palabra al resultado final)
    if palabra_actual != "":
        if limpiar_palabra(palabra_actual) == objetivo_limpio:
            resultado += reemplazo
        else:
            resultado += palabra_actual

    return resultado
