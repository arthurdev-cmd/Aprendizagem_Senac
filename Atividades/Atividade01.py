listanumeros = [5, 8, 3, 8, 10, 8]
x = 8

indices = []

for i in range(len(listanumeros)):
    if listanumeros[i] == x:
        indices.append(i)

print("Indices encontrados: ", indices)