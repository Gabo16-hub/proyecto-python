cantidad = int(input("Cantidad de palabras: "))

palabras = []

print("Palabras:")

for contador in range(cantidad):
    palabra = input()
    palabras.append(palabra)

print("Lista invertida:")

for posicion in range(cantidad - 1, -1, -1):
    print(palabras[posicion])