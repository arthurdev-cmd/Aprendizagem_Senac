def calcular_media_ponderada(notaprova, notatrabalho, peso1, peso2):
    return (notaprova * peso1 + notatrabalho * peso2) / (peso1 + peso2)

print("Digite as notas e os pesos do aluno: ")

notaprova = float(input("nota da prova: "))
notatrabalho = float(input("nota do trabalho: "))

peso1 = float(input("peso da prova: "))
peso2 = float(input("peso do trabalho: "))

media = calcular_media_ponderada(
    notaprova,
    notatrabalho,
    peso1,
    peso2
)

print(f'\nA média ponderada do aluno é: {media:.2f}')

if media >= 5:
    print(f'Parabéns! Você foi aprovado. Média: {media:.2f}')
else:
    print(f'Você foi reprovado, melhore. Média: {media:.2f}')