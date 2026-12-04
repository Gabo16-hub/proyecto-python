anio = int(input("Año: "))

if anio % 400 == 0:
    print("El año", anio, "es bisiesto.")

elif anio % 100 == 0:
    print("El año", anio, "no es bisiesto.")

elif anio % 4 == 0:
    print("El año", anio, "es bisiesto.")

else:
    print("El año", anio, "no es bisiesto.")