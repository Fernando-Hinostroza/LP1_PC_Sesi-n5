def reemplazar_texto(nombre_archivo: str, texto_buscar: str, texto_reemplazo: str, salida: str = "resultado.txt"):
    try:
        reemplazos = 0
        with open(nombre_archivo, "r", encoding="utf-8") as archivo, open(salida, "w", encoding="utf-8") as archivo_salida:
            for linea in archivo:
                reemplazos += linea.count(texto_buscar)
                archivo_salida.write(linea.replace(texto_buscar, texto_reemplazo))

        print(f"Proceso terminado. Se realizaron {reemplazos} reemplazos.")
    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no existe.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    try:
        archivo = input("Ingrese el nombre del archivo: ").strip()
        if not archivo:
            raise ValueError("Debe ingresar un nombre de archivo válido.")
        
        buscar = input("Texto a buscar: ").strip()
        if not buscar:
            raise ValueError("Debe ingresar un texto válido a buscar.")

        reemplazar = input("Texto a reemplazar: ").strip()
        reemplazar_texto(archivo, buscar, reemplazar)

    except ValueError as e:
        print(f"Entrada inválida: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
