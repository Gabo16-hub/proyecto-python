segundos = int(input("Segundos: "))

horas = segundos // 3600

minutos = (segundos % 3600) // 60

segundos_restantes = segundos % 60

print("-----------------------------")
print(segundos, "segundos equivalen a:")
print(horas, "hora(s)")
print(minutos, "minuto(s)")
print(segundos_restantes, "segundo(s)")
print("-----------------------------")