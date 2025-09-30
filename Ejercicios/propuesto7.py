class Empleado:
    def __init__(self, nombre: str, salario: float, cargo: str):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo

    def __str__(self) -> str:
        return f"{self.nombre} - {self.cargo} - S/. {self.salario:.2f}"

def leer_empleados(nombre_archivo="empleados.txt"):
    empleados = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        if not lineas:
            print(f"El archivo '{nombre_archivo}' está vacío.")
            return empleados

        for i, linea in enumerate(lineas, start=1):
            try:
                partes = linea.strip().split(",")
                if len(partes) != 3:
                    raise ValueError("Formato inválido, se esperaban 3 datos.")

                nombre, salario, cargo = partes
                nombre = nombre.strip()
                cargo = cargo.strip()

                if not nombre.replace(" ", "").isalpha():
                    raise ValueError("El nombre solo debe contener letras.")

                if not salario.replace(".", "", 1).isdigit():
                    raise ValueError("El salario debe ser un número válido.")

                salario = float(salario)
                if salario <= 0:
                    raise ValueError("El salario debe ser positivo.")

                empleado = Empleado(nombre, salario, cargo)
                empleados.append(empleado)

            except ValueError as e:
                print(f"Error en línea {i}: {e}")
            except Exception as e:
                print(f"Error inesperado en línea {i}: {e}")

        return empleados

    except FileNotFoundError:
        print(f"Error: El archivo '{nombre_archivo}' no existe.")
        return []
    except PermissionError:
        print(f"Error: No se tienen permisos para leer el archivo '{nombre_archivo}'.")
        return []
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
        return []

def mostrar_empleados(empleados):
    if not empleados:
        print("No hay empleados registrados.")
    else:
        print("\n=== Lista de empleados ===")
        for emp in empleados:
            print(emp)

if __name__ == "__main__":
    archivo = input("Ingrese el nombre del archivo de empleados (por defecto 'empleados.txt'): ").strip()
    if not archivo:
        archivo = "empleados.txt"

    lista_empleados = leer_empleados(archivo)
    mostrar_empleados(lista_empleados)
