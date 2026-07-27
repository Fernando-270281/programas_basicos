# Programa para calcular el Indice de Masa Corporal (IMC)

peso = float(input("<Ingresa tu peso en kg: "))
altura = float(input("Ingresa tu altura en metros (ej. 1.75): "))

imc = peso / (altura ** 2)
print(f"Tu Indice de Masa Corporal (IMC) es : {imc:.2f}")