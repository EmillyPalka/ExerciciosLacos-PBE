numero = int(input("Digite um número inteiro positivo: "))

contador = 0
maior = numero

print(numero)

while numero != 1:
    if numero % 2 == 0:
        numero = numero // 2
    else:
        numero = (numero * 3) + 1

    print(numero)

    contador += 1

    if numero > maior:
        maior = numero

print(f"Iterações: {contador}")
print(f"Maior número atingido: {maior}")