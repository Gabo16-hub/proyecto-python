cantidad = int(input("Cantidad de productos: "))

productos = []

print("\nProductos:")

for i in range(cantidad):
    producto = input()
    productos.append(producto)

print("\nLista de compras:\n")

for i in range(cantidad):
    print(i + 1, ".", productos[i])