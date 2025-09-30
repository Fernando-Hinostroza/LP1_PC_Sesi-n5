class Estudiante:
    def __init__(self, nombre, edad, genero, calificaciones):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not isinstance(edad, int) or edad <= 0:
            raise ValueError("La edad debe ser un número entero positivo.")
        if genero.lower() not in ("masculino", "femenino", "otro"):
            raise ValueError("El género debe ser 'Masculino', 'Femenino' u 'Otro'.")
        if not calificaciones:
            raise ValueError("Debe ingresar al menos una calificación.")
        for nota in calificaciones:
            if not isinstance(nota, (int, float)) or nota < 0 or nota > 20:
                raise ValueError("Las calificaciones deben estar entre 0 y 20.")
        self.nombre = nombre.strip()
        self.edad = edad
        self.genero = genero.capitalize()
        self.calificaciones = calificaciones

    def calcular_promedio(self):
        return sum(self.calificaciones) / len(self.calificaciones)

    def __str__(self):
        return (f"Nombre: {self.nombre}, Edad: {self.edad}, Género: {self.genero}, "
                f"Promedio: {self.calcular_promedio():.2f}")

def pedir_calificaciones():
    calificaciones = []
    while True:
        try:
            entrada = input("Ingrese una calificación (0-20) o 'fin' para terminar: ").strip().lower()
            if entrada == "fin":
                break
            nota = float(entrada)
            if 0 <= nota <= 20:
                calificaciones.append(nota)
            else:
                print("La calificación debe estar entre 0 y 20.")
        except ValueError:
            print("Entrada inválida. Ingrese un número válido o 'fin'.")
    return calificaciones

def guardar_estudiantes(nombre_archivo, estudiantes):
    try:
        with open(nombre_archivo, "w", encoding="utf-8", newline="") as f:
            f.write("Nombre,Edad,Género,Calificaciones\n")
            for est in estudiantes:
                cal_str = ";".join(str(n) for n in est.calificaciones)
                linea = f"{est.nombre},{est.edad},{est.genero},{cal_str}\n"
                f.write(linea)
        print(f"Datos guardados correctamente en '{nombre_archivo}'.")
    except PermissionError:
        print(f"Permisos insuficientes para escribir en '{nombre_archivo}'.")
    except Exception as e:
        print(f"Ocurrió un error al guardar los datos: {e}")

def main():
    estudiantes = []
    print("Registro de estudiantes\n")

    while True:
        try:
            nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ").strip()
            if nombre.lower() == "salir":
                break

            edad_str = input("Ingrese la edad del estudiante: ").strip()
            if not edad_str.isdigit():
                raise ValueError("La edad debe ser un número entero positivo.")
            edad = int(edad_str)

            genero = input("Ingrese el género (Masculino/Femenino/Otro): ").strip()

            calificaciones = pedir_calificaciones()
            if not calificaciones:
                print("Debe ingresar al menos una calificación.")
                continue

            estudiante = Estudiante(nombre, edad, genero, calificaciones)
            estudiantes.append(estudiante)
            print("Estudiante agregado correctamente.\n")

        except ValueError as e:
            print(f"Error: {e}\n")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}\n")

    print("\nListado de estudiantes registrados:\n")
    for est in estudiantes:
        print(est)

    if estudiantes:
        while True:
            resp = input("\n¿Desea guardar los resultados en un archivo? (S/n): ").strip().lower()
            if resp in ("", "s", "si"):
                nombre_arch = input("Nombre de archivo a guardar (por defecto 'estudiantes.txt'): ").strip()
                if not nombre_arch:
                    nombre_arch = "estudiantes.txt"
                guardar_estudiantes(nombre_arch, estudiantes)
                break
            elif resp in ("n", "no"):
                print("Los datos no fueron guardados en archivo.")
                break
            else:
                print("Respuesta no válida. Ingrese 'S' para sí o 'n' para no.")

if __name__ == "__main__":
    main()

