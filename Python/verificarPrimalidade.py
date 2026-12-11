#Escrever no terminal se o numero é primo ou não 
#lista de numeros primos de 0 a 78000
#NumeroPrimo = Divisivel apenas por 1 e por ele mesmo
#Primo se dividores = 2

for numero in range(2, 78001):
    primo = True

    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print(numero)
