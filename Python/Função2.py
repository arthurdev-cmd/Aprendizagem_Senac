def menor_numero(lista):
    # Considera o primeiro número da lista como o menor inicialmente.
    menor = lista[0]

    # Inicializa o índice na primeira posição da lista.
    indice = 0
    # Repete enquanto o índice estiver dentro da lista.
    while indice < len(lista):
        # Obtém o número da posição indicada pelo índice.
        numero = lista[indice]

        # Verifica se o número atual é menor que o menor encontrado.
        if numero < menor:
            # Atualiza o menor número encontrado.
            menor = numero

        # Avança para o próximo elemento da lista.
        indice += 1

    # Devolve o menor número encontrado pela função.
    return menor

# Lista de números que será enviada para a função.
numeros = [10, 5, 2, 8, 15, 3]

# Chama a função e imprime o menor número encontrado.
print("O menor número é: ", menor_numero(numeros))

