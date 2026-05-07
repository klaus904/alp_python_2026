print("calculadora de numeros reais")
print("1. soma")
print("2. subtração")
print("3. multiplicação")
print("4. divisão")

opcao = int(input("escolha a operacao (1/2/3/4): "))

num1 = float(input("digite o primeiro número: "))
num2 = float(input("digite o segundo número: "))

if opcao== 1:
    resultado = num1 + num2
    