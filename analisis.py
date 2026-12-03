# 1. Normalizacion de palabras.
# 2. Extraccion de palabras.
# 3. Frecuencia de palabras.
# 4. Deteccion de palindromos.
# 5 Encontrar palíndomos
# 6. Comprobar anagramas.
# 7. Encontrar anagramas
# 8. Busqueda de posiciones.
# 9. Estadisticas de signos de puntuacion.
# 10. Extraccion de numeros.

# FUNCION 1: NORMALIZAR PALABRAS
# Convierte las letras a minusculas y elimina tildes.
def normalizar(palabra):
    palabra = palabra.lower()
    vocales_con_tilde = "áéíóúü"
    vocales_sin_tilde = "aeiouu"
    resultado = ""
    for letra in palabra:
        if letra in vocales_con_tilde:
            posicion = vocales_con_tilde.index(letra)
            resultado += vocales_sin_tilde[posicion]
        else:
            resultado += letra
    return resultado
    
# FUNCION 2: EXTRAER PALABRAS
# Separa el texto en palabras y elimina signos de puntuacion y espacios.
# Devuelve una lista con todas las palabras.
def extraer_palabras(texto):
    palabras = []
    palabra = ""

    for caracter in texto:
        if caracter.isalpha():
            palabra += caracter
        else:
            if palabra != "":
                palabras.append(palabra)
                palabra = ""
    # Agrega la ultima palabra si existe.
    if palabra != "":
        palabras.append(palabra)
    return palabras
    
# FUNCION 3: FRECUENCIA DE PALABRAS    
# Cuenta cuantas veces aparece cada palabra.
# Utiliza un diccionario donde:
# - La clave es la palabra.
# - El valor es su cantidad de apariciones.
def frecuencia_palabras(texto):
    palabras = extraer_palabras(texto)
    frecuencias = {}
  
    for palabra in palabras:
        palabra = normalizar(palabra)
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1
    return frecuencias
    
# FUNCION 4: DETECCION DE PALINDROMOS
# Comprueba si una palabra se lee igual de izquierda a derecha y de derecha a izquierda.
def es_palindromo(palabra):
    palabra = normalizar(palabra)
    inversa = palabra[::-1]
    return len(palabra) > 1 and palabra == inversa

# FUNCION 5: ENCONTRAR PALINDROMOS
# Recorre todas las palabras del texto.
# Identifica los palindromos y evita repetirlos en la lista de resultados.
def encontrar_palindromos(texto):
    palabras = extraer_palabras(texto)
    palindromos = []

    for palabra in palabras:
        palabra = normalizar(palabra)
        if es_palindromo(palabra):
            if palabra not in palindromos:
                palindromos.append(palabra)
    return palindromos

# FUNCION 6: COMPROBAR ANAGRAMAS
# Comprueba si dos palabras contienen exactamente las mismas letras y la misma cantidad de cada una.
# Utiliza un diccionario para contar las letras (codigo con ayuda de IA)
def son_anagramas(palabra1, palabra2):
    palabra1 = normalizar(palabra1)
    palabra2 = normalizar(palabra2)
    if len(palabra1) != len(palabra2):
        return False

    letras1 = {}
    letras2 = {}

    for letra in palabra1:
        if letra in letras1:
            letras1[letra] += 1
        else:
            letras1[letra] = 1
    for letra in palabra2:
        if letra in letras2:
            letras2[letra] += 1
        else:
            letras2[letra] = 1
    return letras1 == letras2
    
# FUNCION 7: BUSCAR ANAGRAMAS
# Recibe una palabra introducida por el usuario y busca sus anagramas dentro del texto.
# Devuelve una lista sin resultados repetidos.
def encontrar_anagramas(texto):
    palabras = extraer_palabras(texto)

    grupos = []
    utilizadas = []

    for i in range(len(palabras)):
        if i not in utilizadas:

            grupo = [palabras[i]]
            utilizadas.append(i)

            for j in range(i + 1, len(palabras)):
                if j not in utilizadas:
                    if son_anagramas(palabras[i], palabras[j]):
                        # Evita agregar palabras repetidas
                        repetida = False
                        for palabra in grupo:
                            if normalizar(palabra) == normalizar(palabras[j]):
                                repetida = True
                        if not repetida:
                            grupo.append(palabras[j])
                        utilizadas.append(j)
            if len(grupo) > 1:
                grupos.append(grupo)
    return grupos
    
# FUNCION 8: BUSQUEDA DE POSICIONES
# Busca todas las apariciones de una palabra dentro del texto
# Devuelve una lista de tuplas: (numero de palabra, posicion del caracter).
# La posicion de palabra comienza en 1.
# La posicion del caracter comienza en 0.
def buscar_posiciones(palabra, texto):
    palabra = normalizar(palabra)
    palabras = extraer_palabras(texto)
    posiciones = []
    posicion_caracter = 0

    for numero, candidata in enumerate(palabras, start=1):
        posicion = texto.lower().find(
            candidata.lower(), posicion_caracter)
        if normalizar(candidata) == palabra:
            posiciones.append((numero, posicion))
        posicion_caracter = posicion + len(candidata)
    return posiciones


# FUNCION 9: ESTADISTICAS DE SIGNOS DE PUNTUACION
# Cuenta las apariciones de cada signo de puntuacion. Devuelve un diccionario con los signos y sus cantidades: (signo, # de apariciones)
def estadisticas_puntuacion(texto):
    signos = {",": 0,
        ".": 0,
        ";": 0,
        ":": 0,
        "?": 0,
        "!": 0,
        "¿": 0,
        "¡": 0,
        '"': 0,
        "'": 0,
        "(": 0,
        ")": 0,
        "[": 0,
        "]": 0,
        "{": 0,
        "}": 0,
        "-": 0,
        "_": 0,
        "...": 0}
    # Recorre cada caracter del texto.
    for caracter in texto:
        if caracter in signos:
            signos[caracter] += 1
    return signos

# FUNCION 10: EXTRAER NUMEROS
# Identifica las secuencias de digitos presentes en el texto y las guarda en una lista.
def extraer_numeros(texto):
    numeros = []
    numero = ""
    for caracter in texto:
        if caracter.isdigit():
            numero += caracter
        else:
            if numero != "":
                numeros.append(numero)
                numero = ""
    # Agrega el ultimo numero si existe.
    if numero != "":
        numeros.append(numero)
    return numeros
  
