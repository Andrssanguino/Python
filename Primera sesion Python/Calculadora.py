print("Primer numero: ")
numero1 = float(input("> "))

print("Segundo numero: ")
numero2 = float(input("> "))

suma = numero1 + numero2

resta = numero1 - numero2

multiplicacion = numero1 * numero2

division = numero1 / numero2

if numero2 != 0:
    division = "Esta indefinido"

potencia = numero1 ** numero2

modulo = numero1 % numero2


print(f"""
    Suma {suma}
    Resta {resta}
    Multiplicacion {multiplicacion}
    Division {division}
    Potencia {potencia}
    Modulo {modulo}
    """)