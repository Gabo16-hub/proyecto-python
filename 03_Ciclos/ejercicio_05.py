cantidad = int(input("Cantidad de notas: "))

suma = 0

print("Notas:")

for contador in range(cantidad):
    nota = float(input())
    suma = suma + nota

promedio = suma / cantidad

print("El promedio de las notas es:", round(promedio, 2))