import os

# Clase Producto
class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.nombre},{self.cantidad},{self.precio}"


# Clase Inventario
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    # Cargar productos al iniciar el programa
    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()  # crear archivo si no existe
                print("Archivo creado correctamente.")

            with open(self.archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 3:
                        nombre = datos[0]
                        cantidad = int(datos[1])
                        precio = float(datos[2])
                        self.productos.append(Producto(nombre, cantidad, precio))

            print("Inventario cargado correctamente.")

        except Exception as e:
            print("Error al cargar el archivo:", e)

    # Guardar productos en archivo
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos:
                    f.write(str(producto) + "\n")
            print("Inventario guardado correctamente.")

        except Exception as e:
            print("Error al guardar el archivo:", e)

    # Agregar producto
    def agregar_producto(self, nombre, cantidad, precio):
        self.productos.append(Producto(nombre, cantidad, precio))
        self.guardar_en_archivo()
        print("Producto agregado correctamente.")

    # Mostrar productos
    def mostrar_productos(self):
        if not self.productos:
            print("No hay productos en el inventario.")
        else:
            for producto in self.productos:
                print(f"Nombre: {producto.nombre} | Cantidad: {producto.cantidad} | Precio: ${producto.precio}")


# MENÚ PRINCIPAL
def menu():
    inventario = Inventario()

    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inventario.agregar_producto(nombre, cantidad, precio)

        elif opcion == "2":
            inventario.mostrar_productos()

        elif opcion == "3":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()