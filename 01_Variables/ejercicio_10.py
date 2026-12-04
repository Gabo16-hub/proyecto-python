pesos = float(input("Pesos colombianos: "))

dolar = 4000
euro = 4600

dolares = pesos / dolar
euros = pesos / euro

print("------------------------------")
print("Pesos colombianos: $", int(pesos), sep="")
print("Dolares:", "$" + format(dolares, ".2f"), "USD")
print("Euros: €" + format(euros, ".2f"), "EUR")
print("------------------------------")