class Funcionario:
    def __init__(self, salario):
        self.salario = salario

    def calcular_salario(self):
        return self.salario


class FuncionarioCLT(Funcionario):
    def __init__(self, salario, desconto):
        super().__init__(salario)
        self.desconto = desconto

    def calcular_salario(self):
        return self.salario - (self.salario * self.desconto)


class FuncionarioPJ(Funcionario):
    def __init__(self, salario, acrescimo):
        super().__init__(salario)
        self.acrescimo = acrescimo

    def calcular_salario(self):
        return self.salario + (self.salario * self.acrescimo)


salario = 1621
desconto = 0.10
acrescimo = 0.15

funcionarios = [
    FuncionarioCLT(salario, desconto),
    FuncionarioPJ(salario, acrescimo),
]

for funcionario in funcionarios:
    print(funcionario.calcular_salario())