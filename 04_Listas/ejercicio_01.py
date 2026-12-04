cantidad = int(input("Cantidad de números: "))

numeros = []

print("Números:")

for contador in range(cantidad):
    numero = int(input())
    numeros.append(numero)

mayor = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > mayor:
        mayor = numero

    if numero < menor:
        menor = numero

print("Mayor:", mayor)
print("Menor:", menor)