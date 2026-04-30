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
print(inventario)



# Definir registrar_venta(producto, cantidad)

# Definir anadir_producto(producto, cantidad, precio)

# Definir mostrar_inventario()

# Llamar a actualizar_precio con el segundo producto

# Llamar a registrar_venta con el primer producto

# Llamar a anadir_producto con un producto nuevo

# Llamar a mostrar_inventario