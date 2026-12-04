cantidad = int(input("Cantidad de elementos: "))

lista1 = []
lista2 = []
lista3 = []

print("\nLista 1:")

for i in range(cantidad):
    numero = int(input())
    lista1.append(numero)

print("\nLista 2:")

for i in range(cantidad):
    numero = int(input())
    lista2.append(numero)

# Combinar las dos listas
for numero in lista1:
    lista3.append(numero)

for numero in lista2:
    lista3.append(numero)

print("\nLista combinada:\n")

for numero in lista3:
    print(numero)