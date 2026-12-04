precio = float(input("Precio: "))
descuento = float(input("Descuento: "))

valor_descuento = precio * descuento / 100

precio_final = precio - valor_descuento

print("------------------------------")
print("Precio original: $", int(precio), sep="")
print("Descuento aplicado: $", int(valor_descuento), sep="")
print("Precio final: $", int(precio_final), sep="")
print("------------------------------")