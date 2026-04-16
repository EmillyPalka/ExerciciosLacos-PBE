numero = int(input("Digite um número inteiro positivo: "))

soma = 0
divisores = []

for i in range(1, numero):
    if numero % i == 0:
        divisores.append(i)
        soma += i

print(f"Divisores: {divisores}")

if soma == numero:
    print(f"{numero} é um número perfeito!")
else:
    print(f"{numero} não é um número perfeito.")