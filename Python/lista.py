lista = []

# Lê números até que um negativo seja informado
while True:
    numero = int(input("Digite um número positivo (negativo para parar): "))

    if numero < 0:
        break

    lista.append(numero)

# Número a ser procurado
x = int(input("Digite o número X: "))

# Verificação
if x in lista:
    print("X pertence à lista")
else:
    print("X não pertence à lista")