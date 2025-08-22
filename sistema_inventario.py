# sistema_inventario.py
# Sistema de Gestión de Inventarios Mejorado
# Autor: Paul Figueroa
# Universidad: Universidad Estatal Amazónica
# Materia: Programación en Python
# Fecha: 24/08/2025
# Descripción:
#   Este programa implementa un sistema de gestión de inventarios que almacena la
#   información en un archivo de texto. Incluye manejo de excepciones y mensajes
#   informativos para el usuario.

import os

class Producto:
    def __init__(self, codigo, nombre, cantidad, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.codigo},{self.nombre},{self.cantidad},{self.precio}"


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        if not os.path.exists(self.archivo):
            print("El archivo de inventario no existe. Se creará uno nuevo.")
            open(self.archivo, "w").close()
            return

        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    try:
                        codigo, nombre, cantidad, precio = linea.strip().split(",")
                        self.productos[codigo] = Producto(codigo, nombre, int(cantidad), float(precio))
                    except ValueError:
                        print(f"⚠ Error al procesar línea: {linea.strip()} (posible archivo corrupto)")
        except FileNotFoundError:
            print("Archivo no encontrado. Se creará uno nuevo.")
            open(self.archivo, "w").close()
        except PermissionError:
            print("Error: No tienes permisos para leer el archivo de inventario.")

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos.values():
                    f.write(str(producto) + "\n")
        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo de inventario.")

    def agregar_producto(self, producto):
        if producto.codigo in self.productos:
            print("⚠ Ya existe un producto con ese código.")
            return
        self.productos[producto.codigo] = producto
        self.guardar_en_archivo()
        print(f"✅ Producto '{producto.nombre}' agregado exitosamente.")

    def actualizar_producto(self, codigo, cantidad=None, precio=None):
        if codigo not in self.productos:
            print("⚠ El producto no existe en el inventario.")
            return
        if cantidad is not None:
            self.productos[codigo].cantidad = cantidad
        if precio is not None:
            self.productos[codigo].precio = precio
        self.guardar_en_archivo()
        print(f"✅ Producto '{self.productos[codigo].nombre}' actualizado.")

    def eliminar_producto(self, codigo):
        if codigo in self.productos:
            eliminado = self.productos.pop(codigo)
            self.guardar_en_archivo()
            print(f"🗑 Producto '{eliminado.nombre}' eliminado del inventario.")
        else:
            print("⚠ No se encontró el producto a eliminar.")

    def mostrar_inventario(self):
        if not self.productos:
            print("📦 El inventario está vacío.")
            return
        print("\n--- Inventario Actual ---")
        for producto in self.productos.values():
            print(f"Código: {producto.codigo} | Nombre: {producto.nombre} | Cantidad: {producto.cantidad} | Precio: {producto.precio}")
        print("--------------------------")


def menu():
    inventario = Inventario()

    while True:
        print("\n--- Sistema de Gestión de Inventarios ---")
        print("1. Mostrar inventario")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inventario.mostrar_inventario()

        elif opcion == "2":
            codigo = input("Ingrese código: ")
            nombre = input("Ingrese nombre: ")
            try:
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                producto = Producto(codigo, nombre, cantidad, precio)
                inventario.agregar_producto(producto)
            except ValueError:
                print("⚠ Error: La cantidad debe ser un número entero y el precio un número decimal.")

        elif opcion == "3":
            codigo = input("Ingrese código del producto a actualizar: ")
            try:
                cantidad = input("Nueva cantidad (deje vacío si no desea cambiar): ")
                precio = input("Nuevo precio (deje vacío si no desea cambiar): ")
                inventario.actualizar_producto(
                    codigo,
                    int(cantidad) if cantidad else None,
                    float(precio) if precio else None
                )
            except ValueError:
                print("⚠ Error: Datos ingresados inválidos.")

        elif opcion == "4":
            codigo = input("Ingrese código del producto a eliminar: ")
            inventario.eliminar_producto(codigo)

        elif opcion == "5":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("⚠ Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    menu()
