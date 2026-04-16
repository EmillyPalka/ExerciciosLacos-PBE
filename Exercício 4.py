n = 1
soma = 0
contador = 0

while True:
    termo = 1 / n

    if termo < 0.001:
        break

    soma += termo
    contador += 1
    n += 1

print(f"Quantidade de termos: {contador}")
print(f"Soma final: {soma}")