import os

class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        self.nombre = nombre.strip()
        self.precio = precio
        self.cantidad = cantidad

    def __str__(self) -> str:
        return f"{self.nombre} - Precio: ${self.precio:.2f} - Stock: {self.cantidad}"

    def formato_archivo(self) -> str:
        return f"{self.nombre},{self.precio},{self.cantidad}\n"

def cargar_productos(nombre_archivo: str) -> dict:
    productos = {}
    if os.path.exists(nombre_archivo):
        try:
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    partes = linea.strip().split(",")
                    if len(partes) == 3:
                        nombre, precio, cantidad = partes
                        try:
                            producto = Producto(nombre, float(precio), int(cantidad))
                            productos[nombre] = producto
                        except ValueError:
                            continue
        except Exception as e:
            print(f"Error al cargar los productos: {e}")
    return productos

def guardar_productos(nombre_archivo: str, productos: dict):
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for producto in productos.values():
                archivo.write(producto.formato_archivo())
        print("Productos guardados correctamente.")
    except Exception as e:
        print(f"Error al guardar los productos: {e}")

def mostrar_menu():
    print("\nMENÚ DE GESTIÓN DE PRODUCTOS")
    print("1) Agregar producto")
    print("2) Mostrar lista de productos")
    print("3) Buscar producto por nombre")
    print("4) Actualizar precio de un producto")
    print("5) Eliminar producto")
    print("6) Salir")

def main():
    nombre_archivo = "productos.txt"
    productos = cargar_productos(nombre_archivo)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            try:
                nombre = input("Nombre del producto: ").strip()
                precio = float(input("Precio del producto: "))
                cantidad = int(input("Cantidad en stock: "))

                if nombre in productos:
                    print("El producto ya existe. Usa otra opción para actualizarlo.")
                else:
                    productos[nombre] = Producto(nombre, precio, cantidad)
                    print("Producto agregado correctamente.")
            except ValueError as e:
                print(f"Entrada inválida: {e}")

        elif opcion == "2":
            if productos:
                print("\nLista de productos:")
                for producto in productos.values():
                    print("-", producto)
            else:
                print("No hay productos registrados.")

        elif opcion == "3":
            nombre = input("Ingrese el nombre del producto a buscar: ").strip()
            producto = productos.get(nombre)
            if producto:
                print("Producto encontrado:", producto)
            else:
                print("Producto no encontrado.")

        elif opcion == "4":
            nombre = input("Ingrese el nombre del producto a actualizar: ").strip()
            if nombre in productos:
                try:
                    nuevo_precio = float(input("Ingrese el nuevo precio: "))
                    if nuevo_precio <= 0:
                        raise ValueError("El precio debe ser mayor que 0.")
                    productos[nombre].precio = nuevo_precio
                    print("Precio actualizado correctamente.")
                except ValueError as e:
                    print(f"Entrada inválida: {e}")
            else:
                print("Producto no encontrado.")

        elif opcion == "5":
            nombre = input("Ingrese el nombre del producto a eliminar: ").strip()
            if nombre in productos:
                del productos[nombre]
                print("Producto eliminado correctamente.")
            else:
                print("Producto no encontrado.")

        elif opcion == "6":
            guardar_productos(nombre_archivo, productos)
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()
