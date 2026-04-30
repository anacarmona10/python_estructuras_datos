# Definir inventario con tres productos [nombre, cantidad, precio]
inventario = [
    ["manzanas", 10, 2500],
    ["bananos", 5, 1800],
    ["leche", 8, 3200]
]

print(inventario)


# Definir actualizar_precio(producto, nuevo_precio)
def actualizar_precio(nombre, nuevo_precio):
    for producto in inventario:
        if producto[0] == nombre:
            producto[2] = nuevo_precio
            print(f"Precio actualizado para {nombre}")
            return
    print("Producto no encontrado")

actualizar_precio("manzanas", 3000)
# print(inventario)



# Definir registrar_venta(producto, cantidad)

def registrar_venta(nombre, cantidad):
    for producto in inventario:
        if producto[0] == nombre:
            if producto[1] >= cantidad:
                producto[1] -= cantidad
                print(f"Venta realizada de {cantidad} {nombre}")
            else:
                print("No hay suficiente stock")
            return
    print("Producto no encontrado")

registrar_venta("bananos", 2)
# print(inventario)

# Definir anadir_producto(producto, cantidad, precio)

def añadir_producto(nombre, cantidad, precio):
    for producto in inventario:
        if producto[0] == nombre:
            producto[1] += cantidad
            print(f"Stock actualizado para {nombre}")
            return
    
    inventario.append([nombre, cantidad, precio])
    print(f"Producto {nombre} añadido")

añadir_producto("pan", 15, 2000)
# print(inventario)

# Definir mostrar_inventario()
def mostrar_inventario():
    print("\n--- INVENTARIO ---")
    for producto in inventario:
        nombre, cantidad, precio = producto
        print(f"{nombre} | Cantidad: {cantidad} | Precio: {precio}")

mostrar_inventario()