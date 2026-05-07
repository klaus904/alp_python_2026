valor = float(input("Digite o valor total da compra: "))

print("\nforma de pagamento")
print("1 - À vista (15% de desconto)")
print("2 - Cartão de débito (10% de desconto)")
print("3 - Cartão de crédito (5%  de desconto)")

codigo = int(input("escolha o código da forma de pagamento: "))

if codigo == 1:
    desconto = 15

elif codigo == 2:
    desconto = 10

elif codigo == 3:
    desconto = 5

else:
    print("codigo inválido")
    exit()

valor_final = valor - (valor * desconto / 100)

print(f"Valor final a pagar: R$ {valor_final:.2f}")