# Importa suporte para declarar uma classe abstrata e um método obrigatório.
from abc import ABC, abstractmethod


# Representa um livro e controla a quantidade disponível para empréstimo.
class Livro:
    # Guarda o título, o autor e o número de exemplares disponíveis.
    def __init__(self, titulo, autor, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade = quantidade  # privado (encapsulado)

    # Retorna o número atual de exemplares disponíveis.
    def get_quantidade(self):
        return self.__quantidade

    # Empresta um exemplar se houver disponibilidade e retorna o resultado.
    def emprestar(self):
        if self.__quantidade > 0:
            self.__quantidade -= 1
            return f"Livro '{self.titulo}' emprestado com sucesso."
        return f"Livro '{self.titulo}' indisponível."

    # Registra a devolução de um exemplar e retorna uma mensagem.
    def devolver(self):
        self.__quantidade += 1
        return f"Livro '{self.titulo}' devolvido com sucesso."


# Define uma interface comum para usuários da biblioteca.
class UsuarioBiblioteca(ABC):
    # Guarda o nome e deixa o limite de empréstimos para as subclasses definirem.
    def __init__(self, nome):
        self.nome = nome

    # Exige que cada tipo de usuário informe seu limite de empréstimos.
    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass


# Representa um aluno, cujo limite de empréstimos é três livros.
class Aluno(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 3


# Representa um professor, cujo limite de empréstimos é dez livros.
class Professor(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 10


# Cria um livro e usuários de exemplo para demonstrar o sistema.
livro = Livro("Dom Casmurro", "Machado de Assis", 1)
aluno = Aluno("Ana")
professor = Professor("Carlos")

# Demonstra empréstimo, indisponibilidade, devolução e consulta ao estoque.
print(livro.emprestar())                 # sucesso
print(livro.emprestar())                 # indisponível
print(livro.devolver())                  # devolvido
print("Quantidade:", livro.get_quantidade())

# Exibe o limite de empréstimos definido para cada categoria de usuário.
print(f"{aluno.nome} (Aluno) pode pegar {aluno.consultar_limite_emprestimos()} livros.")
print(f"{professor.nome} (Professor) pode pegar {professor.consultar_limite_emprestimos()} livros.")