numero1 = int(input("Numero 1: "))
numero2 = int(input("Numero 2: "))
numero3 = int(input("Numero 3: "))

if numero1 >= numero2 and numero1 >= numero3:
    print("El numero mayor es:", numero1)

elif numero2 >= numero1 and numero2 >= numero3:
    print("El numero mayor es:", numero2)

else:
    print("El numero mayor es:", numero3)