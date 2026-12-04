compra = float(input("Valor de la compra: "))

if compra > 500000:
    descuento = compra * 0.10
    total = compra - descuento

else:
    descuento = 0
    total = compra

print("------------------------------")
print("Descuento: $", int(descuento), sep="")
print("Total a pagar: $", int(total), sep="")
print("------------------------------")