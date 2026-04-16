senhaFixa = 12345
tentativas = 3

while tentativas > 0:
    tentativas -= 1
    senha = int(input("Digite a senha: "))

    if tentativas == 0:
        print("Acesso Bloqueado")
        break

    elif senha == senhaFixa:
        print("Login realizado com sucesso!")
        break

    elif senha != senhaFixa:
        print(f"Senha incorreta!, você ainda possui {tentativas} tentativas")
