
kilometros = float(input("Kilómetros recorridos: "))
litros = float(input("Litros consumidos: "))
precio = float(input("Precio del litro (€): "))

consumo = litros / kilometros * 100
coste = litros * precio

print("Consumo:", format(consumo, ".2f"), "litros cada 100 km")
print("Coste del viaje:", format(coste, ".2f"), "€")
