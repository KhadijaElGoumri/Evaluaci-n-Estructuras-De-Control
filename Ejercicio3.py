importe = float(input("Importe de la compra: "))

if importe < 0:
    print("Error: importe incorrecto")

elif importe >= 60:
    envio = 0

else:
    envio = 5

total = importe + envio

print("Gastos de envío:", envio)
print("Total a pagar:", total)