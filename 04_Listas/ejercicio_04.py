cantidad = int(input("Cantidad de números: "))

numeros = []

print("Lista:")

for contador in range(cantidad):
    numero = int(input())
    numeros.append(numero)

buscar = int(input("Número a buscar: "))

encontrado = False

for posicion in range(cantidad):
    if numeros[posicion] == buscar:
        print("El número", buscar, "se encuentra en la posición", posicion)
        encontrado = True

if encontrado == False:
    print("El número", buscar, "no se encuentra en la lista.")