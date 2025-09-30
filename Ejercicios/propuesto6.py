def palabras_unicas(archivo_entrada="entrada.txt", archivo_salida="unicas.txt"):
    try:
        with open(archivo_entrada, "r", encoding="utf-8") as f:
            contenido = f.read()

        if not contenido.strip():
            print(f"El archivo '{archivo_entrada}' está vacío.")
            return

        palabras = contenido.lower().split()

        contador = {}
        for palabra in palabras:
            palabra = "".join(c for c in palabra if c.isalnum())
            if palabra:
                contador[palabra] = contador.get(palabra, 0) + 1

        unicas = [palabra for palabra, cant in contador.items() if cant == 1]

        if not unicas:
            print("No se encontraron palabras únicas en el archivo.")
            return

        with open(archivo_salida, "w", encoding="utf-8") as f:
            f.write("\n".join(unicas))

        print(f"Se encontraron {len(unicas)} palabras únicas. Guardadas en '{archivo_salida}'.")

    except FileNotFoundError:
        print(f"Error: El archivo '{archivo_entrada}' no existe.")
    except PermissionError:
        print(f"Error: No se tienen permisos para leer/escribir en los archivos.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    try:
        archivo = input("Ingrese el nombre del archivo de entrada (por defecto 'entrada.txt'): ").strip()
        if not archivo:
            archivo = "entrada.txt"
        palabras_unicas(archivo)
    except Exception as e:
        print(f"Error en la ejecución: {e}")
