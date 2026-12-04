numero1 = float(input("Numero 1: "))
numero2 = float(input("Numero 2: "))

print("Seleccione una operacion:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

operacion = int(input("Operacion: "))

if operacion == 1:
    resultado = numero1 + numero2
    print("Resultado:", resultado)

elif operacion == 2:
    resultado = numero1 - numero2
    print("Resultado:", resultado)

elif operacion == 3:
    resultado = numero1 * numero2
    print("Resultado:", resultado)

elif operacion == 4:
    if numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("No se puede dividir entre cero.")

else:
    print("Operacion no valida.")