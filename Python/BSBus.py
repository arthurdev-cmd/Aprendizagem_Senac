salario = 1621
desconto = 7.5 / 100


class funcionário:
    def __init__(self, salario, desconto):
        self.salario = salario
        self.desconto = desconto


    def calcular_salario(self):
        return self.salario - self.desconto

class sindicato(funcionário):
    def calcular_salario(self):
        self.salario = 4250.12
        return super().calcular_salario() 

class motoristas(funcionário):
    def calcular_salario(self):
        self.salario = 2987.50
        return super().calcular_salario()

class cobradores(funcionário):
    def calcular_salario(self):
        self.salario = 2100.67
        return super().calcular_salario()

funcionários = [
    sindicato(salario, desconto), 
    motoristas(salario, desconto), 
    cobradores(salario, desconto)
]

for funcionario in funcionários:
    print(funcionario.calcular_salario())
