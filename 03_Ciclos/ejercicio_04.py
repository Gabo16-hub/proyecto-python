numero = int(input("Número: "))

factorial = 1
contador = 1

while contador <= numero:
    factorial = factorial * contador
    contador = contador + 1

print("El factorial de", numero, "es:", factorial)