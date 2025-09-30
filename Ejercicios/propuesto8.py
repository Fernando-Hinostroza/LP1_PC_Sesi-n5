class Empleado:    
    def __init__(self, nombre: str, salario: float, cargo: str):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if salario < 0:
            raise ValueError("El salario no puede ser negativo.")
        if not cargo.strip():
            raise ValueError("El cargo no puede estar vacío.")

        self.nombre = nombre.strip()
        self.salario = salario
        self.cargo = cargo.strip()

    def __str__(self):
        return f"{self.nombre} - {self.cargo} (${self.salario:.2f})"

class GrupoEmpleados:
    def __init__(self):
        self.empleados = []

    def agregar_empleado(self, empleado: Empleado):
        self.empleados.append(empleado)

    def salario_promedio(self) -> float:
        if not self.empleados:
            raise ValueError("No hay empleados en el grupo para calcular el promedio.")
        return sum(emp.salario for emp in self.empleados) / len(self.empleados)

def cargar_empleados_desde_archivo(nombre_archivo: str) -> GrupoEmpleados:
    grupo = GrupoEmpleados()
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                try:
                    nombre, salario_str, cargo = linea.strip().split(",")
                    salario = float(salario_str)
                    empleado = Empleado(nombre, salario, cargo)
                    grupo.agregar_empleado(empleado)
                except ValueError as e:
                    print(f"Error en la línea '{linea.strip()}': {e}")
    except FileNotFoundError:
        print(f"El archivo '{nombre_archivo}' no existe.")
    return grupo

def main():
    archivo = "empleados.txt"
    grupo = cargar_empleados_desde_archivo(archivo)

    if grupo.empleados:
        print("\nLista de empleados:")
        for emp in grupo.empleados:
            print(emp)

        try:
            promedio = grupo.salario_promedio()
            print(f"\nSalario promedio del grupo: ${promedio:.2f}")
        except ValueError as e:
            print(f"Error{e}")

if __name__ == "__main__":
    main()
