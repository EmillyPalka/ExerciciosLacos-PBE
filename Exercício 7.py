matriz = []

soma = 0
maior = None
soma_diagonal = 0
pares = 0

for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input(f"Digite o valor para posição [{i}][{j}]: "))
        linha.append(valor)

        soma += valor

        if maior is None or valor > maior:
            maior = valor

        if i == j:
            soma_diagonal += valor

        if valor % 2 == 0:
            pares += 1

    matriz.append(linha)

print("\nMatriz:")
for linha in matriz:
    print(linha)

print(f"\nSoma total: {soma}")
print(f"Maior valor: {maior}")
print(f"Soma da diagonal principal: {soma_diagonal}")
print(f"Quantidade de números pares: {pares}")