cantidad = int(input("Cantidad de números: "))

numeros = []
pares = 0
impares = 0

print("Números:")

for contador in range(cantidad):
    numero = int(input())
    numeros.append(numero)

    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)