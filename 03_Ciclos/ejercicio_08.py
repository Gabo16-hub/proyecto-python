palabra = input("Palabra: ")

vocales = 0

for letra in palabra:
    if letra.lower() in "aeiouáéíóú":
        vocales = vocales + 1

print("La palabra contiene", vocales, "vocales.")