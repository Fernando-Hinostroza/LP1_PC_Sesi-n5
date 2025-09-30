def convertir_mayusculas(archivo_entrada="entrada.txt", archivo_salida="salida.txt"):
    try:
        with open(archivo_entrada, "r", encoding="utf-8") as f:
            contenido = f.read()

        if not contenido.strip():
            print(f"El archivo '{archivo_entrada}' está vacío.")
            return

        contenido_mayus = contenido.upper()

        with open(archivo_salida, "w", encoding="utf-8") as f:
            f.write(contenido_mayus)

        print(f"El contenido de '{archivo_entrada}' fue convertido a mayúsculas y guardado en '{archivo_salida}'.")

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
        convertir_mayusculas(archivo)
    except Exception as e:
        print(f"Error en la ejecución: {e}")
