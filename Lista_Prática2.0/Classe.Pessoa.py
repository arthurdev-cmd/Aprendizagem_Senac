# Representa uma pessoa e controla a idade por meio de acesso encapsulado.
class Pessoa:
    # Guarda o nome e inicializa a idade usando a validação do setter.
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = 0
        self.set_idade(idade)

    # Retorna a idade armazenada no atributo privado.
    def get_idade(self):
        return self.__idade

    # Aceita somente idades não negativas e mantém o valor anterior em caso de erro.
    def set_idade(self, nova_idade):
        if nova_idade < 0:
            print("Erro: a idade não pode ser menor que zero.")
        else:
            self.__idade = nova_idade


# Cria uma pessoa de exemplo com nome Julia e idade inicial de 19 anos.
p = Pessoa("Julia", 19)
# Exibe o nome público e consulta a idade usando o getter.
print(p.nome)            # Julia
print(p.get_idade())     # 19

# Atualiza a idade para um valor válido e mostra o resultado.
p.set_idade(25)
print(p.get_idade())     # 25

# Testa uma idade inválida e confirma que a idade anterior é mantida.
p.set_idade(-5)          # Erro: a idade não pode ser menor que zero.
print(p.get_idade())     # 25
