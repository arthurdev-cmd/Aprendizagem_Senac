# Importa recursos para declarar uma classe abstrata e seu método obrigatório.
from abc import ABC, abstractmethod


# Define informações e comportamento salarial comuns aos funcionários.
class Funcionario(ABC):
    # Guarda o nome e o número de matrícula do funcionário.
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    # Obriga cada tipo concreto de funcionário a implementar o cálculo salarial.
    @abstractmethod
    def calcular_salario(self):
        pass


# Representa um funcionário CLT e calcula o salário após desconto de 11%.
class FuncionarioCLT(Funcionario):
    # Inicializa os dados comuns e guarda o salário-base.
    def __init__(self, nome, matricula, salario_base):
        super().__init__(nome, matricula)
        self.salario_base = salario_base

    # Subtrai do salário-base o desconto fixo de 11%.
    def calcular_salario(self):
        desconto = self.salario_base * 0.11  # desconto de 11% (ex.: INSS)
        return self.salario_base - desconto


# Representa um prestador PJ remunerado pelo valor da hora trabalhada.
class FuncionarioPJ(Funcionario):
    # Guarda valor-hora e total de horas junto aos dados comuns do funcionário.
    def __init__(self, nome, matricula, valor_hora, horas_trabalhadas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    # Calcula o pagamento multiplicando valor-hora pelo total de horas.
    def calcular_salario(self):
        return self.valor_hora * self.horas_trabalhadas


# Cria exemplos de funcionário CLT e PJ.
clt = FuncionarioCLT("Ana", 101, 3000)
pj = FuncionarioPJ("Bruno", 102, 50, 160)

# Calcula e mostra o salário de cada funcionário.
print(f"{clt.nome} (CLT): R$ {clt.calcular_salario():.2f}")
print(f"{pj.nome} (PJ): R$ {pj.calcular_salario():.2f}")