nombre = input("Ingrese el nombre del empleado: ")
horas = int(input("Ingrese las horas trabajadas: "))
valor_hora = int(input("Ingrese el valor de la hora: "))

salario = horas * valor_hora

print("------------------------------")
print("INFORMACION DEL EMPLEADO")
print("------------------------------")
print("Empleado:", nombre)
print("Horas trabajadas:", horas)
print("Valor por hora: $", valor_hora)
print("Salario total: $", salario)
print("------------------------------")