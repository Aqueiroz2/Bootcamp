menu = """

[d] - Deposito
[s] - Saque
[e] - Extrato
[q] - Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor de deposito: "))

        if valor > 0:
            saldo += valor
            extrato += f'Déposito: R$ {valor:.2f}\n'
            print(f'✅ O valor R$ {valor:.2f} foi depositado com sucesso!.')
        else:
            print("❌ Erro, digite um valor válido!")
    elif opcao == "s":
        saque = float(input("Informe o valor de Saque: "))

        if numero_saques >= LIMITE_SAQUES:
            print(" Número de saques diários atingido.")
        elif saque > saldo:
            print("\n⚠️ Saldo Insuficiente ")
        elif saque > limite:
            print("O valor do saque excede o limite permitido (R$ 500,00).")
        elif saque > 0:
            saldo -= saque
            extrato += f'Saque: R$ {saque:.2f}\n'
            numero_saques += 1
            print(f"✅ O valor R${saque:.2f} foi retirado com sucesso!")

        else:
            print("❌ Valor inválido para saque.")


    elif opcao == "e":
        print("\n=========== EXTRATO ===========")
        print("Não foram realizadas movimentações recentes."
    if not extrato else extrato)
        print(f'\nSaldo: R$ {saldo:.2f}')
        print("================================")

    elif opcao == "q":
        print("✅ Saindo do sistema. Obrigado por utilizar nossos canais!")
        break
    else:
        print("❌ Erro, digite uma opção válida.")