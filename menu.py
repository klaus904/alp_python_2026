n1 = float(input("digite o primeiro numero positivo: "))
n2 = float(input("digite o segundo numero positivo: "))

print("\nMENU")
print("1. media ponderada (pesos 2 e 3)")
print("2. quadrado da soma dos 2 números")
print("3. cubo do menor numero")

opcao = int(input("escolha uma opção: "))

if opcao == 1:
    media = (n1 * 2 + n2 * 3) / 5
    print("media ponderada:", media)

elif opcao == 2:
    resultado = (n1 + n2) ** 2
    print("quadrado da soma:", resultado)

elif opcao == 3:
    menor = min(n1, n2)
    resultado = menor ** 3
    print("cubo do menor número:", resultado)

else:
    print("opção inválida")