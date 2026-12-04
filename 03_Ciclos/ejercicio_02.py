numero = int(input("Número: "))

contador = 1

while contador <= numero:
    if contador % 2 == 0:
        print(contador, end=" ")
    contador = contador + 1