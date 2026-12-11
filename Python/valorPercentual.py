def calcular_desconto(valor, percentual):
    return valor - (valor * percentual / 100)

print("Digite o valor: ")
valor = float(input())

print("Digite o percentual de desconto: ")
percentual = float(input())

desconto = calcular_desconto(valor, percentual)
print(f"O valor com desconto é: R${desconto:.2f}")
