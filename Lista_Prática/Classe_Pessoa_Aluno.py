class Pessoa:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

class Aluno(Pessoa):
    def __init__(self, nome, idade, cpf, matricula):
        super().__init__(nome, idade, cpf)
        self.matricula = matricula

def exibir_dados_aluno(aluno):
    print("Nome: ", aluno.nome)
    print("Idade: ", aluno.idade)
    print("CPF: ", aluno.cpf)
    print("Matrícula: ", aluno.matricula)

aluno1 = Aluno("Arthur", 19, "089.245.678-90", "220255")
exibir_dados_aluno(aluno1)