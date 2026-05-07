peso = float(input("digite o peso (kg): "))
altura = float(input("digite a altura (m): "))

imc = peso / (altura ** 2)

print(f"o IMC do aluno é: {imc}")

if imc >40: print (f"")