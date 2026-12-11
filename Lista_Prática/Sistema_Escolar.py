class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, eu sou {self.nome} e tenho {self.idade} anos.")


class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula, nota):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.nota = nota

    def apresentar(self):
        print(f"Aluno {self.nome}, {self.idade} anos, matrícula {self.matricula}, nota {self.nota}.")


class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario

    def apresentar(self):
        print(f"Professor {self.nome}, {self.idade} anos, leciona {self.disciplina} e recebe R$ {self.salario:.2f}.")


class Coordenador(Pessoa):
    def __init__(self, nome, idade, setor, salario):
        super().__init__(nome, idade)
        self.setor = setor
        self.salario = salario

    def apresentar(self):
        print(f"Coordenador {self.nome}, {self.idade} anos, responsável pelo setor {self.setor} e recebe R$ {self.salario:.2f}.")


pessoas = [
    Pessoa("Arthur", 19),
    Aluno("Julia", 19, "2024001", 8.5),
    Professor("Dudu", 35, "Sociologia", 4500),
    Coordenador("Luciano", 42, "Pedagógico", 6000),
]

for pessoa in pessoas:
    pessoa.apresentar()