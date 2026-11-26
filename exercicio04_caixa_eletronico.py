saldo = 2000.0


def ler_valor(mensagem):
    """Pede um valor numérico; retorna None se for inválido."""
    try:
        return float(input(mensagem).replace(",", "."))
    except ValueError:
        print("Valor inválido. Digite um número.")
        return None


opcao = 0
while opcao != 4:
    print("CAIXA ELETRÔNICO")
    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida.")
        continue
 
    if opcao == 1:
        print(f"Saldo atual: R$ {saldo}")

    elif opcao == 2:
        valor = ler_valor("Digite o valor do depósito: ")
        if valor is not None:
            if valor > 0:
                saldo += valor
                print("Depósito realizado com sucesso.")
                print(f"Saldo atual: R$ {saldo}")
            else:
                print("Valor inválido. O depósito deve ser maior que zero.")

    elif opcao == 3:
        valor = ler_valor("Digite o valor do saque: ")
        if valor is not None:
            if valor <= 0:
                print("Valor inválido. O saque deve ser maior que zero.")
            elif valor > saldo:
                print("Saldo insuficiente.")
            else:
                saldo -= valor
                print("Saque realizado com sucesso.")
                print(f"Saldo atual: R$ {saldo}")

    elif opcao == 4:
        print("Obrigado por utilizar o caixa eletrônico. Até logo!")
    else:
        print("Opção inválida.")
