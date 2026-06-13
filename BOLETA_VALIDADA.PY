boleta = []

import os
os.system("cls")


def agregar_producto(nombre, precio):

    if nombre.strip() == "":
        print("Error: El nombre del producto no puede estar vacío.")
        return

    if precio <= 0:
        print("Error: El precio debe ser mayor que cero.")
        return

    for producto in boleta:
        if producto["nombre"].lower() == nombre.lower():
            print("Error: El producto ya existe en la boleta.")
            return

    producto = {"nombre": nombre, "precio": precio}
    boleta.append(producto)
    print(f"Producto '{nombre}' agregado correctamente.")


def calcular_total():
    total = 0
    for producto in boleta:
        total = total + producto["precio"]
    return total


def mostrar_boleta():
    if len(boleta) == 0:
        print("La boleta está vacía.")
    else:
        print("\n------ BOLETA ------")
        for producto in boleta:
            print(f"{producto['nombre']} - ${producto['precio']}")
        print(f"TOTAL: ${calcular_total()}")
        print("--------------------\n")


def actualizar_precio(nombre, nuevo_precio):

    if nuevo_precio <= 0:
        print("Error: El nuevo precio debe ser mayor que cero.")
        return

    for producto in boleta:
        if producto["nombre"].lower() == nombre.lower():
            producto["precio"] = nuevo_precio
            print(f"Precio de '{nombre}' actualizado a ${nuevo_precio}.")
            return

    print(f"Producto '{nombre}' no encontrado.")


def eliminar_producto(nombre):
    for producto in boleta:
        if producto["nombre"].lower() == nombre.lower():
            boleta.remove(producto)
            print(f"Producto '{nombre}' eliminado.")
            return

    print(f"Producto '{nombre}' no encontrado.")


opcion = ""

while opcion != "6":

    print("\n=== BOLETA DE PRODUCTOS ===")
    print("1. Agregar producto")
    print("2. Calcular total")
    print("3. Mostrar boleta")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese nombre del producto: ")

        try:
            precio = float(input("Ingrese precio: "))
            agregar_producto(nombre, precio)
        except ValueError:
            print("Error: El precio debe ser un número válido.")
        input("\nPresione ENTER para continuar...")
        os.system("cls")

    elif opcion == "2":
        print("Total de la boleta: $", calcular_total())
        input("\nPresione ENTER para continuar...")
        os.system("cls")

    elif opcion == "3":
        mostrar_boleta()
        input("\nPresione ENTER para continuar...")
        os.system("cls")

    elif opcion == "4":
        nombre = input("Producto a actualizar: ")

        try:
            nuevo_precio = float(input("Nuevo precio: "))
            actualizar_precio(nombre, nuevo_precio)
        except ValueError:
            print("Error: El precio debe ser un número válido.")
        input("\nPresione ENTER para continuar...")
        os.system("cls")

    elif opcion == "5":
        nombre = input("Producto a eliminar: ")
        eliminar_producto(nombre)
        input("\nPresione ENTER para continuar...")
        os.system("cls")

    elif opcion == "6":
        print("Saliendo del sistema...")

    else:
        print("Opción inválida")

input("\nPresione ENTER para continuar...")
os.system("cls")