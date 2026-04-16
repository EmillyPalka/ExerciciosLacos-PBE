while True:
    numero = int(input("Digite um número inteiro (Digite 0 sair para encerrar o programa): "))

    if numero < 0:
        print("Número invalido. Digite um número positivo!")
    elif numero == 0:
        print("Você saiu do programa!")
        break

    fatorial = 1
    passos = ""

    for i in range(numero, 0, -1):
        fatorial *= i
        passos += str(i)
        if i > 1:
            passos += " x "

    print(f"{numero}! = {passos} = {fatorial}")