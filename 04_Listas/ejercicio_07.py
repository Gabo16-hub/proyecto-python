cantidad = int(input("Cantidad de números: "))

numeros = []

print("\nLista:")

for i in range(cantidad):
    numero = int(input())
    numeros.append(numero)

# Ordenar los números de menor a mayor
for i in range(cantidad):
    for j in range(cantidad - 1):
        if numeros[j] > numeros[j + 1]:
            auxiliar = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = auxiliar

print("\nLista ordenada:\n")

for numero in numeros:
    print(numero)