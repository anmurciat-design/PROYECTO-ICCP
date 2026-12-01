from utilidades import leer_archivo, guardar_archivo, extraer_palabras

from transformacion import cifrado_cesar, reemplazar_palabra

def mostrar_menu() -> None:
    print("\n--- PROCESADOR DE TEXTO ---")
    print("1. Frecuencia de palabras")
    print("2. Detectar palíndromos")
    print("3. Detectar anagramas")
    print("4. Buscar posición de una palabra")
    print("5. Aplicar cifrado César")
    print("6. Reemplazar una palabra")
    print("7. Salir")


def ofrecer_guardado(texto_modificado: str):
    #Ofrece al usuario la opción de guardar el resultado en un archivo .txt
    opcion = input("¿Deseas guardar el resultado en un archivo .txt? (s/n): ").lower()
    if opcion == "s":
        ruta_salida = input("Nombre del archivo de salida (ej. salida.txt): ")
        if guardar_archivo(ruta_salida, texto_modificado):
            print(f"Archivo guardado correctamente en '{ruta_salida}'.")
        else:
            print("No se pudo guardar el archivo.")


def main():
    ruta = input("Ingresa la ruta del archivo .txt (ej. texto_prueba.txt): ")
    texto = leer_archivo(ruta)

    if texto == "":
        print("Error: el archivo no existe o está vacío.")
        return

    palabras = extraer_palabras(texto)
    print(f"Archivo cargado con éxito. Total de palabras: {len(palabras)}")

    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-7): ")

        if opcion == "1":
            frecuencias = calcular_frecuencia(palabras)
            top = int(input("¿Cuántas palabras más frecuentes deseas ver?: "))
            for palabra, conteo in frecuencias[:top]:
                print(f"- {palabra}: {conteo}")

        elif opcion == "2":
            palindromos = detectar_palindromos(palabras)
            if len(palindromos) > 0:
                print("Palíndromos encontrados:", palindromos)
            else:
                print("No se encontraron palíndromos.")

        elif opcion == "3":
            anagramas = detectar_anagramas(palabras)
            if len(anagramas) > 0:
                print("Pares de anagramas encontrados:")
                for par in anagramas:
                    print(f"- {par[0]} <-> {par[1]}")
            else:
                print("No se encontraron anagramas.")

        elif opcion == "4":
            objetivo = input("Palabra a buscar: ")
            posiciones = buscar_posiciones(texto, objetivo)
            if len(posiciones) > 0:
                print(f"Apariciones de '{objetivo}' (línea, palabra):")
                for linea, pos in posiciones:
                    print(f"- Línea {linea}, palabra {pos}")
            else:
                print(f"La palabra '{objetivo}' no se encontró en el texto.")

        elif opcion == "5":
            desplazamiento = int(
                input("Desplazamiento (positivo cifra, negativo descifra): ")
            )
            cifrado = cifrado_cesar(texto, desplazamiento)
            print("\nResultado del cifrado:\n")
            print(cifrado)
            ofrecer_guardado(cifrado)

        elif opcion == "6":
            objetivo = input("Palabra a reemplazar: ")
            reemplazo = input("Nueva palabra: ")
            nuevo_texto = reemplazar_palabra(texto, objetivo, reemplazo)
            print("\nTexto modificado:\n")
            print(nuevo_texto)
            ofrecer_guardado(nuevo_texto)

        elif opcion == "7":
            print("Saliendo del procesador de texto.")
            break

        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()