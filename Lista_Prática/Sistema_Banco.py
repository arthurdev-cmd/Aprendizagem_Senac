class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado. Saldo: R$ {self.saldo:.2f}")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado. Saldo: R$ {self.saldo:.2f}")
        else:
            print("Saldo insuficiente.")


class ContaCorrente(ContaBancaria):
    def __init__(self, titular, saldo):
        super().__init__(titular, saldo)
        self.limite = 500

    def sacar(self, valor):
        if valor <= self.saldo + self.limite:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado. Saldo: R$ {self.saldo:.2f}")
        else:
            print("Saldo e limite insuficientes.")


class ContaPoupanca(ContaBancaria):
    def render_juros(self, taxa):
        juros = self.saldo * taxa
        self.saldo += juros
        print(f"Juros de R$ {juros:.2f} aplicados. Saldo: R$ {self.saldo:.2f}")


corrente = ContaCorrente("Arthur", 1000)
poupanca = ContaPoupanca("Julia", 2000)

print("--- Conta Corrente ---")
corrente.depositar(200)
corrente.sacar(1500)   # usa o limite
corrente.sacar(500)    # ultrapassa o limite

print("--- Conta Poupança ---")
poupanca.depositar(500)
poupanca.sacar(300)
poupanca.render_juros(0.05)
poupanca.sacar(5000)   # saldo insuficiente