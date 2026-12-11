class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus


class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario, linguagem):
        super().__init__(nome, salario)
        self.linguagem = linguagem


gerente = Gerente("Carlos", 8000, 2000)
dev = Desenvolvedor("Arthur", 5000, "Python")

print(gerente.nome, gerente.salario, gerente.bonus)
print(dev.nome, dev.salario, dev.linguagem)