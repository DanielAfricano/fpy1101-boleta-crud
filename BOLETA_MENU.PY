boleta=[]
import os
os.system("cls") 

def agregar_producto(nombre,precio):
    producto={"nombre": nombre, "precio": precio }
    boleta.append(producto)
    print(f"producto ' {nombre} ' agregado correctamente.")

def calcular_total():
    total=0
    for prodcuto in boleta:
        total = total + prodcuto["precio"]
    return total

def mostrar_boleta():
    if len(boleta) == 0:
        print("La boleta está vacía.")
    else:
        print("\n------ BOLETA ------")
        for producto in boleta:
            print(f"  {producto['nombre']}  -  ${producto['precio']}")
        print(f"  TOTAL: ${calcular_total()}")
        print("--------------------\n")

def actualizar_precio(nombre, nuevo_precio):
    for producto in boleta:
        if producto["nombre"] == nombre:
            producto["precio"] = nuevo_precio
            print(f"Precio de '{nombre}' actualizado a ${nuevo_precio}.")
            return
    print(f"Producto '{nombre}' no encontrado.")

def eliminar_producto(nombre):
    for producto in boleta:
        if producto["nombre"] == nombre:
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
        precio = int(input("Ingrese precio: "))
        agregar_producto(nombre, precio)
    
    elif opcion == "2":
        print("Total de la boleta: $", calcular_total())
        
    elif opcion == "3":
        mostrar_boleta()
    
    elif opcion == "4":
        nombre = input("Producto a actualizar: ")
        nuevo_precio = int(input("Nuevo precio: "))
        actualizar_precio(nombre, nuevo_precio)

    elif opcion == "5":
        nombre = input("Producto a eliminar: ")
        eliminar_producto(nombre)
    
    elif opcion == "6":
        print("Saliendo del sistema...")

    else:
        print("Opción inválida")

input("Presione ENTER para continuar....")