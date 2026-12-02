from utilidades import leer_archivo, guardar_archivo, extraer_palabras
from analisis import frecuencia_palabras,encontrar_palindromos,encontrar_anagramas, buscar_posiciones,estadisticas_puntuacion,extraer_numeros
from transformacion import cifrado_cesar, reemplazar_palabra

def mostrar_menu():
    print("\n--- PROCESADOR DE TEXTO ---")
    print("1. Frecuencia de palabras")
    print("2. Detectar palíndromos")
    print("3. Detectar anagramas")
    print("4. Buscar posición de una palabra")
    print("5. Aplicar cifrado César")
    print("6. Reemplazar una palabra")
    print("7. Estadísticas de signos de puntuación")
    print("8. Extraer números")
    print("9. Salir")


def ofrecer_guardado(texto_modificado: str):
    # Ofrece al usuario la opción de guardar el resultado en un archivo .txt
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
        opcion = input("Elige una opción (1-9): ")

        if opcion == "1":
            frecuencias = frecuencia_palabras(texto)
            ordenadas = sorted(
                frecuencias.items(), key=lambda par: par[1], reverse=True
            )
            top = int(input("¿Cuántas palabras más frecuentes deseas ver?: "))
            for palabra, conteo in ordenadas[:top]:
                print(f"- {palabra}: {conteo}")

        elif opcion == "2":
            palindromos = encontrar_palindromos(texto)
            if len(palindromos) > 0:
                print("Palíndromos encontrados:", palindromos)
            else:
                print("No se encontraron palíndromos.")

        elif opcion == "3":
            grupos = encontrar_anagramas(texto)
            if len(grupos) > 0:
                print("Grupos de anagramas encontrados:")
                for grupo in grupos:
                    print(f"- {' <-> '.join(grupo)}")
            else:
                print("No se encontraron anagramas.")

        elif opcion == "4":
            objetivo = input("Palabra a buscar: ")
            posiciones = buscar_posiciones(objetivo, texto)
            if len(posiciones) > 0:
                print(
                    f"Apariciones de '{objetivo}' (n.° de palabra, índice de carácter):"
                )
                for num_palabra, pos_caracter in posiciones:
                    print(f"- Palabra #{num_palabra}, carácter {pos_caracter}")
            else:
                print(f"La palabra '{objetivo}' no se encontró en el texto.")

        elif opcion == "5":
            desplazamiento = int(
                input("Desplazamiento: ")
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
            estadisticas = estadisticas_puntuacion(texto)
            hay_signos = False
            print("Signos de puntuación encontrados:")
            for signo, cantidad in estadisticas.items():
                if cantidad > 0:
                    print(f"- '{signo}': {cantidad}")
                    hay_signos = True
            if not hay_signos:
                print("No se encontraron signos de puntuación.")

        elif opcion == "8":
            numeros = extraer_numeros(texto)
            if len(numeros) > 0:
                print("Números encontrados:", numeros)
            else:
                print("No se encontraron números en el texto.")

        elif opcion == "9":
            print("Saliendo del procesador de texto.")
            break

        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
