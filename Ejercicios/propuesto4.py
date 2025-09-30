import csv

class Libro:    
    def __init__(self, titulo: str, autor: str, paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def __str__(self) -> str:
        return f"'{self.titulo}' de {self.autor}, {self.paginas} páginas"

def ingresar_libros():
    libros = []
    print("=== Registro de libros ===")
    while True:
        try:
            titulo = input("Ingrese el título del libro (o 'salir' para terminar): ").strip()
            if titulo.lower() == "salir":
                break
            if not titulo:
                raise ValueError("El título no puede estar vacío.")

            autor = input("Ingrese el autor del libro: ").strip()
            if not autor.replace(" ", "").isalpha():
                raise ValueError("El autor solo debe contener letras y espacios.")

            paginas = input("Ingrese el número de páginas: ").strip()
            if not paginas.isdigit() or int(paginas) <= 0:
                raise ValueError("El número de páginas debe ser un entero positivo.")
            paginas = int(paginas)

            libro = Libro(titulo, autor, paginas)
            libros.append(libro)
            print("Libro agregado con éxito.\n")

        except ValueError as e:
            print(f"Error de validación: {e}\n")
        except Exception as e:
            print(f"Error inesperado: {e}\n")

    return libros

def mostrar_libros(libros):
    if not libros:
        print("No hay libros registrados.")
    else:
        print("\n=== Lista de libros registrados ===")
        for i, libro in enumerate(libros, 1):
            print(f"{i}. {libro}")

def exportar_csv(libros, nombre_archivo="libros.csv"):
    if not libros:
        print("No hay libros para exportar.")
        return

    try:
        with open(nombre_archivo, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["Título", "Autor", "Páginas"])
            for libro in libros:
                escritor.writerow([libro.titulo, libro.autor, libro.paginas])
        print(f"\nDatos exportados correctamente a '{nombre_archivo}'.")
    except Exception as e:
        print(f"Error al exportar a CSV: {e}")

if __name__ == "__main__":
    libros = ingresar_libros()
    mostrar_libros(libros)
    exportar_csv(libros)
