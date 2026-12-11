
lista = [2, 5, 3, 2, 8, 2, 5, 5, 5]

maior = 0
moda = 0

for i in range(len(lista)):
    quantidade = lista.count(lista[i])

    if quantidade > maior:
        maior = quantidade
        moda = lista[i]

print("A moda é:", moda)
