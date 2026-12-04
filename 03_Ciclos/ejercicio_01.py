N = int(input("N: "))

contador = 1
suma = 0

if N > 0:

    while contador <= N:
        suma = suma + contador
        contador = contador + 1

    print("La suma de los primeros", N, "numeros es:", suma)

else:
    print("Debe ingresar un numero entero positivo.")