numero = int(input("Número: "))

contador = 1
divisores = 0

while contador <= numero:
    if numero % contador == 0:
        divisores = divisores + 1

    contador = contador + 1

if divisores == 2:
    print("El número", numero, "es primo.")
else:
    print("El número", numero, "no es primo.")