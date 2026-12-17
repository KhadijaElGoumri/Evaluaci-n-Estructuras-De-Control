
importe = float(input("Importe de la compra (€): "))

premium = input("¿Es cliente premium? (S/N): ").upper()

if importe < 0 or (premium != "S" and premium != "N"):
    print("Error: datos incorrectos")

else:
    if premium == "S" or importe >= 50:
        envio = 0
    else:
        envio = 4.95

    total = importe + envio

    print(f"Gastos de envío: {envio:.2f} €")
    print(f"Total a pagar: {total:.2f} €")
