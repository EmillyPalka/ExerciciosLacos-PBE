saldo = 1000
historico = []

while True:
    print("a. Depositar")
    print("b. Sacar")
    print("c. Ver saldo")
    print("d. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "a":
        valor = float(input("Digite o valor do depósito: "))

        if valor > 0:
            saldo += valor
            historico.append(f"Depósito: +R$ {valor:.2f}")
            print("Depósito realizado com sucesso!")
        else:
            print("Valor inválido!")

    elif opcao == "b":
        valor = int(input("Digite o valor do saque: "))

        if valor <= 0:
            print("Valor inválido!")

        elif valor > saldo:
            print("Saldo insuficiente!")

        elif valor % 2 != 0:
            print("Saque permitido apenas em valores múltiplos de 2!")

        else:
            notas = [100, 50, 20, 10, 5, 2]
            resultado = {}

            restante = valor

            for nota in notas:
                qtd = restante // nota
                if qtd > 0:
                    resultado[nota] = qtd
                    restante -= qtd * nota

            if restante != 0:
                print("Não é possível realizar saque com as notas disponíveis.")
            else:
                saldo -= valor
                historico.append(f"Saque: -R$ {valor}")

                print("Notas entregues:")
                for nota, qtd in resultado.items():
                    print(f"{qtd} nota(s) de R$ {nota}")

    elif opcao == "c":
        print(f"Saldo atual: R$ {saldo:.2f}")

    elif opcao == "d":
        print("\nResumo")
        print(f"Saldo final: R$ {saldo:.2f}")
        print("Histórico de operações:")

        for op in historico:
            print(op)

        print("Você saiu do programa!")
        break

    else:
        print("Opção inválida!")