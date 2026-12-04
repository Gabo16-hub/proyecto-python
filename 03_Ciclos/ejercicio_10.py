cantidad = int(input("Cantidad de términos: "))

a = 0
b = 1

for contador in range(cantidad):
    print(a, end=" ")

    siguiente = a + b
    a = b
    b = siguiente