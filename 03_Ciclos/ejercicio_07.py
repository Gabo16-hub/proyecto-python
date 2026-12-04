numero = int(input("Número: "))

suma = 0
contador = 1

while contador <= numero:
    if contador % 2 != 0:
        suma = suma + contador

    contador = contador + 1

print("La suma de los números impares es:", suma)