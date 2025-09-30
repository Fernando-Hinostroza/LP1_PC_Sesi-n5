def obtener_multiplos(nombre_archivo: str, n: int, salida: str = "multiplos.txt"):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read().split()

        numeros = []
        for item in contenido:
            try:
                numeros.append(int(item))
            except ValueError:
                print(f"Aviso: '{item}' no es un número válido y será ignorado.")

        if not numeros:
            print("No se encontraron números válidos en el archivo.")
            return

        multiplos = [str(num) for num in numeros if num % n == 0]

        with open(salida, "w", encoding="utf-8") as archivo_salida:
            archivo_salida.write("\n".join(multiplos))

        print(f"Archivo '{salida}' generado con {len(multiplos)} múltiplos de {n}.")

    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no existe.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    try:
        archivo = input("Ingrese el nombre del archivo de entrada: ").strip()
        if not archivo:
            raise ValueError("Debe ingresar un nombre de archivo válido.")
        
        n = int(input("Ingrese el número para obtener múltiplos: "))
        if n == 0:
            raise ValueError("El número no puede ser cero.")
        
        obtener_multiplos(archivo, n)

    except ValueError as e:
        print(f"Entrada inválida: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
