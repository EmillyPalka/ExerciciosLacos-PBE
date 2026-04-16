import math

inicio = int(input("Digite o número inicial do intervalo: "))
fim = int(input("Digite o número final do intervalo: "))

if inicio >= fim:
    print("Erro: o valor do início deve ser menor que o fim")
else:
    primos = []

    for n in range(inicio, fim + 1):
        if n < 2:
            continue

        primo = True
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                primo = False
                break

        if primo:
            primos.append(n)

    print("Quantidade de primos:", len(primos))
    print("Primos no intervalo:", primos)