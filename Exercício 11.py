N = int(input("Digite um número inteiro: "))

primo = [True] * (N + 1)
primo[0] = primo[1] = False

for i in range(2, int(N ** 0.5) + 1):
    if primo[i]:
        for j in range(i * i, N + 1, i):
            primo[j] = False

lista_primos = []

for i in range(2, N + 1):
    if primo[i]:
        lista_primos.append(i)

print("Números primos:", lista_primos)
print("Quantidade de primos:", len(lista_primos))