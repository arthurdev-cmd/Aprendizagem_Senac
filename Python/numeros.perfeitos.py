num = int(input("Digite um número:"))
limite = num - 1

soma = 0
for i in range( limite ):
    if i == 0:
        continue
    elif num % i == 0:
        soma += i

if soma == num:
    print(f"{num} é um numero perfeito.")
else:
    print(f"{num} é um numero imperfeito.")
























    