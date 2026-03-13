from models import *

print("-----------CLIENTES-----------\n")

cli1 = Cliente(100, "Daniel", "diego@gmail.com")
cli2 = Cliente(102, "Ana", "ana@gmail.com")
cli3 = Cliente(103, "Luis", "luis@gmail.com")
cli4 = Cliente(104, "Adrian", "adrian@gmail.com")
cli5 = Cliente(105, "Jesus", "yisus@gmail.com")
cli6 = Cliente(106, "Pablo", "pablo@gmail.com")
cli7 = Cliente(107, "Fernando", "ferchin@gmail.com")
cli8 = Cliente(108, "Denisse", "denis@gmail.com")
cli9 = Cliente(109, "Diana", "diana@gmail.com")
cli10 = Cliente(110, "Geovany", "geovany@gmail.com")

print(cli1.nombre)
print(cli2.nombre)
print(cli3.nombre)
print(cli4.nombre)
print(cli5.nombre)
print(cli6.nombre)
print(cli7.nombre)
print(cli8.nombre)
print(cli9.nombre)
print(cli10.nombre)

print("\n-----------EMPLEADOS-----------\n")

empl1 = Empleado(1, "Carlos", "carlos@gmail.com", "EMPL01", "Barista")
empl2 = Empleado(2, "Sheldon", "sheldon@gmail.com", "EMPL02", "Barista")
empl3 = Empleado(3, "Dayana", "dayana@gmail.com", "EMPL03", "Barista")
empl4 = Empleado(5, "Carmen", "carmen@gmail.com", "EMPL04", "Barista")
empl5 = Empleado(4, "Montse", "montse@gmail.com", "EMPL05", "Mesero")
empl6 = Empleado(6, "Mary", "mary@gmail.com", "EMPL06", "Mesero")
empl7 = Empleado(7, "Marlon", "marlon@gmail.com", "EMPL07", "Mesero")
empl8 = Empleado(8, "David", "david@gmail.com", "EMPL08", "Mesero")
empl9 = Empleado(9, "Edgar", "edgar@gmail.com", "EMPL09", "Mesero")
empl10 = Empleado(10, "Diego", "diego@gmail.com", "EMPL10", "Gerente")

print(empl1.nombre, "trabaja de:", empl1.rol)
print(empl2.nombre, "trabaja de:", empl2.rol)
print(empl3.nombre, "trabaja de:", empl3.rol)
print(empl4.nombre, "trabaja de:", empl4.rol)
print(empl5.nombre, "trabaja de:", empl5.rol)
print(empl6.nombre, "trabaja de:", empl6.rol)
print(empl7.nombre, "trabaja de:", empl7.rol)
print(empl8.nombre, "trabaja de:", empl8.rol)
print(empl9.nombre, "trabaja de:", empl9.rol)
print(empl10.nombre, "trabaja de:", empl10.rol)

print("\n-----------BEBIDAS-----------\n")

beb1 = Bebida(1, "Cafe Americano", 40, "Grande", "Caliente")
beb2 = Bebida(2, "Leche", 20, "Mediano", "Caliente")
beb3 = Bebida(3, "Cafe Helado", 35, "Grande", "Frio")
beb4 = Bebida(4, "Capuchino", 65, "Grande", "Caliente")
beb5 = Bebida(5, "Frappe", 55, "Mediano", "Frio")
beb6 = Bebida(6, "Té Helado", 35, "Chico", "Frio")
beb7 = Bebida(7, "Latte", 50, "Grande", "Caliente")
beb8 = Bebida(8, "Matcha", 50, "Mediano", "Caliente")
beb9 = Bebida(9, "Café Expresso", 65, "Grande", "Caliente")
beb10 = Bebida(10, "Chocolate", 55, "Chico", "Caliente")

print(beb1.nombre)
print(beb2.nombre)
print(beb3.nombre)
print(beb4.nombre)
print(beb5.nombre)
print(beb6.nombre)
print(beb7.nombre)
print(beb8.nombre)
print(beb9.nombre)
print(beb10.nombre)

print("\n-----------PSOTRES-----------\n")

pos1 = Postre(10, "Pastel de Chocolate", 65, False)
pos2 = Postre(11, "Galletas", 25, True)
pos3 = Postre(12, "Pay", 55, False)
pos4 = Postre(13, "Pastel Tres Leches", 60, True)
pos5 = Postre(14, "Panque", 45, False)
pos6 = Postre(15, "Tarta de manzana", 30, True)
pos7 = Postre(16, "Carlota", 45, False)
pos8 = Postre(17, "Flan Napolitano", 55, True)
pos9 = Postre(18, "Panquesito", 35, False)
pos10 = Postre(19, "Hot Cake", 40, True)

print(pos1.nombre)
print(pos2.nombre)
print(pos3.nombre)
print(pos4.nombre)
print(pos5.nombre)
print(pos6.nombre)
print(pos7.nombre)
print(pos8.nombre)
print(pos9.nombre)
print(pos10.nombre)

print("\n-----------PEDIDOS-----------\n")

pedido1 = Pedido(101)
pedido2 = Pedido(102)
pedido3 = Pedido(103)
pedido4 = Pedido(104)
pedido5 = Pedido(105)
pedido6 = Pedido(106)
pedido7 = Pedido(107)
pedido8 = Pedido(108)
pedido9 = Pedido(109)
pedido10 = Pedido(110)

pedido1.agregarProducto(beb1)
pedido1.agregarProducto(pos1)

pedido2.agregarProducto(beb2)
pedido2.agregarProducto(pos2)

pedido3.agregarProducto(beb3)
pedido3.agregarProducto(pos3)

pedido4.agregarProducto(beb4)
pedido4.agregarProducto(pos4)

pedido5.agregarProducto(beb5)
pedido5.agregarProducto(pos5)

pedido6.agregarProducto(beb6)
pedido6.agregarProducto(pos6)

pedido7.agregarProducto(beb7)
pedido7.agregarProducto(pos7)

pedido8.agregarProducto(beb8)
pedido8.agregarProducto(pos8)

pedido9.agregarProducto(beb9)
pedido9.agregarProducto(pos9)

pedido10.agregarProducto(beb10)
pedido10.agregarProducto(pos10)

pedido1.calcularTotal()
pedido2.calcularTotal()
pedido3.calcularTotal()
pedido4.calcularTotal()
pedido5.calcularTotal()
pedido6.calcularTotal()
pedido7.calcularTotal()
pedido8.calcularTotal()
pedido9.calcularTotal()
pedido10.calcularTotal()

pedido1.mostrar_detalle()
pedido2.mostrar_detalle()
pedido3.mostrar_detalle()
pedido4.mostrar_detalle()
pedido5.mostrar_detalle()
pedido6.mostrar_detalle()
pedido7.mostrar_detalle()
pedido8.mostrar_detalle()
pedido9.mostrar_detalle()
pedido10.mostrar_detalle()

print("\n-----------REALIZACION DEL PEDIDO-----------\n")

cli1.realizarPedido(pedido1)
cli1.Historial()

cli2.realizarPedido(pedido2)
cli2.Historial()

cli3.realizarPedido(pedido3)
cli3.Historial()

cli4.realizarPedido(pedido4)
cli4.Historial()

cli5.realizarPedido(pedido5)
cli5.Historial()

cli6.realizarPedido(pedido6)
cli6.Historial()

cli7.realizarPedido(pedido7)
cli7.Historial()

cli8.realizarPedido(pedido8)
cli8.Historial()

cli9.realizarPedido(pedido9)
cli9.Historial()

cli10.realizarPedido(pedido10)
cli10.Historial()

print("\n-----------ACTUALIZACION DEL PEDIDO-----------\n")

empl1.cambiarEstadoPedido(pedido1, "PREPARANDO")
print("Estado actual:", pedido1.estado)
empl1.cambiarEstadoPedido(pedido1, "ENTREGADO")
print("Estado actual:", pedido1.estado)

empl2.cambiarEstadoPedido(pedido2, "PREPARANDO")
print("Estado actual:", pedido2.estado)
empl2.cambiarEstadoPedido(pedido2, "ENTREGADO")
print("Estado actual:", pedido2.estado)

empl3.cambiarEstadoPedido(pedido3, "PREPARANDO")
print("Estado actual:", pedido3.estado)
empl3.cambiarEstadoPedido(pedido3, "ENTREGADO")
print("Estado actual:", pedido3.estado)

empl4.cambiarEstadoPedido(pedido4, "PREPARANDO")
print("Estado actual:", pedido4.estado)
empl4.cambiarEstadoPedido(pedido4, "ENTREGADO")
print("Estado actual:", pedido4.estado)

empl5.cambiarEstadoPedido(pedido5, "PREPARANDO")
print("Estado actual:", pedido5.estado)
empl5.cambiarEstadoPedido(pedido5, "ENTREGADO")
print("Estado actual:", pedido5.estado)

empl6.cambiarEstadoPedido(pedido6, "PREPARANDO")
print("Estado actual:", pedido6.estado)
empl6.cambiarEstadoPedido(pedido6, "ENTREGADO")
print("Estado actual:", pedido6.estado)

empl7.cambiarEstadoPedido(pedido7, "PREPARANDO")
print("Estado actual:", pedido7.estado)
empl7.cambiarEstadoPedido(pedido7, "ENTREGADO")
print("Estado actual:", pedido7.estado)

empl8.cambiarEstadoPedido(pedido8, "PREPARANDO")
print("Estado actual:", pedido8.estado)
empl8.cambiarEstadoPedido(pedido8, "ENTREGADO")
print("Estado actual:", pedido8.estado)

empl9.cambiarEstadoPedido(pedido9, "PREPARANDO")
print("Estado actual:", pedido9.estado)
empl9.cambiarEstadoPedido(pedido9, "ENTREGADO")
print("Estado actual:", pedido9.estado)

empl10.cambiarEstadoPedido(pedido10, "PREPARANDO")
print("Estado actual:", pedido10.estado)
empl10.cambiarEstadoPedido(pedido10, "ENTREGADO")
print("Estado actual:", pedido10.estado)

print("\n-----------INVENTARIO-----------\n")

inv = Inventario()

print("Cafe Americano antes:", inv.cafe_americano)
print("Leche antes:", inv.leche)
print("Cafe Heldo antes:", inv.cafe_helado)
print("Capuchino antes:", inv.capuchino)
print("Frappe antes:", inv.frappe)
print("Té Helado antes:", inv.te_helado)
print("Latte:", inv.latte)
print("Matcha antes:", inv.matcha)
print("Café Expresso antes:", inv.cafe_expresso)
print("Chocolate:", inv.chocolate)


inv.reducirStock()

print("Cafe Americano despues:", inv.cafe_americano)
print("Leche despues:", inv.leche)
print("Cafe Heldo despues:", inv.cafe_helado)
print("Capuchino despues:", inv.capuchino)
print("Frappe despues:", inv.frappe)
print("Té Helado despues:", inv.te_helado)
print("Latte despues:", inv.latte)
print("Matcha despues:", inv.matcha)
print("Café Expresso despues:", inv.cafe_expresso)
print("Chocolate despues:", inv.chocolate)