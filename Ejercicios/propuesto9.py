class Libro:
    def __init__(self, titulo: str, autor: str, anio: int):
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío.")
        if not autor.strip():
            raise ValueError("El autor no puede estar vacío.")
        if not isinstance(anio, int) or anio <= 0:
            raise ValueError("El año de publicación debe ser un número entero positivo.")

        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.anio = anio

    def __str__(self) -> str:
        return f"{self.titulo} - {self.autor} ({self.anio})"

    def formato_archivo(self) -> str:
        return f"{self.titulo},{self.autor},{self.anio}\n"

def guardar_libros_en_archivo(nombre_archivo: str, libros: list):
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for libro in libros:
                archivo.write(libro.formato_archivo())
        print(f"Libros guardados en '{nombre_archivo}' correctamente.")
    except Exception as e:
        print(f"Error al guardar los libros: {e}")

def main():
    libros = []
    print("Registro de libros (escribe 'salir' en el título para terminar).")

    while True:
        try:
            titulo = input("\nIngrese el título del libro: ").strip()
            if titulo.lower() == "salir":
                break

            autor = input("Ingrese el autor: ").strip()
            anio_str = input("Ingrese el año de publicación: ").strip()

            if not anio_str.isdigit():
                raise ValueError("El año debe ser un número entero positivo.")

            anio = int(anio_str)
            libro = Libro(titulo, autor, anio)
            libros.append(libro)
            print(f"Libro agregado: {libro}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")

    if libros:
        guardar_libros_en_archivo("libros.txt", libros)
    else:
        print("No se registraron libros.")

if __name__ == "__main__":
    main()
