numero = int(input("digite um numero inteiro positivo: "))

if numero % 2 == 0:
    resultado = numero ** 2
else:
    resultado = numero ** 3

print("resultado:", resultado)