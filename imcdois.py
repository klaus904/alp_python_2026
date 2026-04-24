peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))
 
imc = peso / (altura * altura)
  
print(f"Seu imc é: {imc:.2f}")

if imc < 18.5:
    print("Situação: Abaixo do peso")
elif imc < 25:
    print("Situação: Peso normal")
elif imc < 30:
    print("Situação: Sobrepeso")
else:
    print("Situação: Obesidade")