Nombre = str(input("Digite su nombre:  "))
Horas = int(input("Digite el numero de horas trabajadas: "))
Costo_hora = int(input("Digite el costo de la hora:  "))

Valor = Horas*Costo_hora

print("El valor total a pagar es: ",Valor, "Gracias")

print(f"Teniendo en cuenta tus horas trabajadas: {Horas}, y tu ganancia por hora es {Costo_hora}, tu ganancia total es de {Valor}")

print("Eres millonario" if Costo_hora >= 100 else "Chambea màs nu bro")