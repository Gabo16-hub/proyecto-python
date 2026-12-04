cantidad = int(input("Cantidad de calificaciones: "))

calificaciones = []
suma = 0

print("Calificaciones:")

for contador in range(cantidad):
    nota = float(input())
    calificaciones.append(nota)
    suma = suma + nota

promedio = suma / cantidad

print("Promedio:", format(promedio, ".2f"))