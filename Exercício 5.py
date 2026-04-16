import random

tentativas = 10
numero = random.randint(1, 100)

while tentativas > 0:
    tentativas -= 1
    palpite = int(input("Digite seu palpite: "))

    diferenca = palpite - numero

    if palpite == numero:
        print(f"Parabéns você acertou!, o número era {numero}, você acertou em {tentativas} tentativas.")
        break
    elif diferenca > 20:
        print(f"Muito alto!, você tem {tentativas} tentativas.")
    elif diferenca > 0:
        print(f"Alto!, você tem {tentativas} tentativas.")
    elif diferenca < -20:
        print(f"Muito baixo!, você tem {tentativas} tentativas.")
    elif diferenca < 0:
        print(f"Baixo!, você tem {tentativas} tentativas.")

    if tentativas == 0:
        print(f"Suas tentativas acabaram! o número era: {numero}.")
