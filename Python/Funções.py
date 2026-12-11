def media(nota1, nota2):
    media = (nota1 + nota2) / 2
    return media

print('Digite as notas do aluno: ')
nota1 = float(input('Nota 1: '))
nota2 = float(input('Nota 2: '))

if media(nota1, nota2) >= 5:
    print(f'Parabéns! Você é um genio!! Sua média é: {media (nota1, nota2)}')
else:
    print(f'Mermão, vá estudar e sai da tela. Sua média é: {media(nota1, nota2)}')