# Define uma conta bancária com saldo privado e operações validadas.
class ContaBancária:
    # Guarda o titular da conta e o saldo inicial informado.
    def __init__(self, cliente, saldo):
        self.cliente = cliente
        self.__saldo = saldo

    # Deposita apenas valores positivos e informa o novo saldo.
    def depositar(self, valor):
        if valor <= 0:
            print("Erro: o valor do depósito deve ser maior que zero.")
            return
        self.__saldo += valor
        print(f"Depósito de R${valor:.2f} realizado com sucesso. Novo saldo: R${self.__saldo:.2f}")

    # Saca um valor positivo se houver saldo suficiente na conta.
    def sacar(self, valor):
        if valor <= 0:
            print("Erro: o valor do saque deve ser maior que zero.")
        elif valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso. Novo saldo: R${self.__saldo:.2f}")
        else:
            print("Saldo insuficiente.")

    # Exibe o saldo atual da conta com duas casas decimais.
    def consultar_saldo(self):
        print(f"Saldo atual: R${self.__saldo:.2f}")


# Cria uma conta de exemplo para o cliente Arthur.
conta = ContaBancária("Arthur", 1000)

# Apresenta a conta e cumprimenta seu titular.
print("Conta Bancária")
print(f"Olá, {conta.cliente}!")

# Mantém o menu ativo até que o usuário escolha a opção de sair.
while True:
    # Mostra as operações disponíveis para a conta.
    print("\nO que deseja fazer?")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Consultar saldo")
    print("4 - Sair")

    # Lê a opção como texto para compará-la com as opções do menu.
    opcao = input("Opção: ")

    # Solicita um valor e executa o depósito.
    if opcao == "1":
        valor = float(input("Digite o valor a ser depositado: "))
        conta.depositar(valor)
    # Solicita um valor e executa o saque.
    elif opcao == "2":
        valor = float(input("Digite o valor a ser sacado: "))
        conta.sacar(valor)
    # Consulta e exibe o saldo sem alterar a conta.
    elif opcao == "3":
        conta.consultar_saldo()
    # Encerra o laço do menu quando o usuário escolhe sair.
    elif opcao == "4":
        print("Saindo...")
        break
    # Informa quando a opção digitada não corresponde ao menu.
    else:
        print("Opção inválida. Tente novamente.")