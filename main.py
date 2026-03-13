from models import *

clientes = []
empleado1 = Empleado(1, "Carlos", "carlos@gmail.com", "EMP01", "Barista")
inventario = Inventario()

cafe_americano = Bebida(1, "Cafe Americano", 40, "Mediano", "Caliente")
leche = Bebida(2, "Leche", 20, "Mediano", "Caliente")
cafe_helado = Bebida(3, "Cafe Helado", 35, "Grande", "Frio")
capuchino = Bebida(4, "Capuchino", 65, "Grande", "Caliente")
frappe = Bebida(5, "Frappe", 55, "Grande", "Frio")
te_helado = Bebida(6, "Te Helado", 35, "Grande", "Frio")
latte = Bebida(7, "Latte", 50, "Grande", "Caliente")
matcha = Bebida(8, "Matcha", 50, "Mediano", "Caliente")
cafe_expresso = Bebida(9, "Cafe Expresso", 65, "Pequeño", "Caliente")
chocolate = Bebida(10, "Chocolate", 55, "Grande", "Caliente")

pastel_chocolate = Postre(11, "Pastel de Chocolate", 65, False)
galletas = Postre(12, "Galletas", 25, False)
pay = Postre(13, "Pay", 55, False)
pastel_tres = Postre(14, "Pastel Tres Leches", 60, False)
panque = Postre(15, "Panque", 45, False)
tarta = Postre(16, "Tarta de Manzana", 30, False)
carlota = Postre(17, "Carlota", 45, False)
flan = Postre(18, "Flan Napolitano", 55, False)
panquesito = Postre(19, "Panquesito", 35, False)
hotcake = Postre(20, "Hot Cake", 40, False)

menu_productos = [cafe_americano, leche, cafe_helado, capuchino, frappe,
    te_helado, latte, matcha, cafe_expresso, chocolate,
    pastel_chocolate, galletas, pay, pastel_tres, panque,
    tarta, carlota, flan, panquesito, hotcake]

def registrar_cliente():

    print("\n---------REGISTRO---------")

    idc = input("ID cliente: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    cliente = Cliente(idc, nombre, correo)

    clientes.append(cliente)

    print("Cliente registraod")


def mostrar_clientes():

    if len(clientes) == 0:
        print("No hay clientes registrados")
        return

    print("\nCLIENTES REGISTRADOS")

    for i, c in enumerate(clientes):
        print(i+1, "-", c.nombre)


def mostrar_menu():

    print("\n---------MENU---------")

    for i, p in enumerate(menu_productos):
        print(i+1, "-", p.nombre, "$", p.precioBase)


def crear_pedido():

    if len(clientes) == 0:
        print("Primero debes registrarte")
        return

    mostrar_clientes()

    cliente_index = int(input("Seleccione cliente: ")) - 1

    cliente = clientes[cliente_index]

    id_pedido = input("ID del pedido: ")

    pedido = Pedido(id_pedido)

    while True:

        mostrar_menu()

        opcion = int(input("Seleccione producto (coloca 0 para terminar): "))

        if opcion == 0:
            break

        if 1 <= opcion <= len(menu_productos):

            producto = menu_productos[opcion-1]

            pedido.agregarProducto(producto)

            inventario.reducirStock()

            print("Producto agregado")

        else:
            print("Opcion invalida")

    pedido.validar_stock()
    pedido.calcularTotal()

    cliente.realizarPedido(pedido)

    print("\nDETALLE DEL PEDIDO")
    pedido.mostrar_detalle()


def ver_historial():

    mostrar_clientes()

    if len(clientes) == 0:
        return

    cliente_index = int(input("Seleccione cliente: ")) - 1

    cliente = clientes[cliente_index]

    cliente.Historial()

while True:

    print("\n---------CAFETERIA PIKACHU---------") #no se me icurrio un nombre mejor jaja
    print("1. Registrar cliente")
    print("2. Crear pedido")
    print("3. Ver historial")
    print("4. Salir")

    opcion = input("Selecciona un numero: ")

    if opcion == "1":
        registrar_cliente()

    elif opcion == "2":
        crear_pedido()

    elif opcion == "3":
        ver_historial()

    elif opcion == "4":
        print("Saliendo del sistema")
        break

    else:
        print("Opcion invalida")