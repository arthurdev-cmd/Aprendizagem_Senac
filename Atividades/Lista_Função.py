def duplicar_lista(lista):
    nova_lista = []

    for item in lista:
        nova_lista.append(item)
        nova_lista.append(item)

    return nova_lista



#Exemplo:

numeros = [1, 2, 3]
resultado = duplicar_lista(numeros)

print(resultado)