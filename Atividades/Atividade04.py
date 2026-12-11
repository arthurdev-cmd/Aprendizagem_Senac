
A = [1, 2, 3, 4, 5]
B = [3, 4, 5, 6, 7]

intersecao = []

for i in range(len(A)):
    if A[i] in B:
        intersecao.append(A[i])

print("Interseção:", intersecao)
