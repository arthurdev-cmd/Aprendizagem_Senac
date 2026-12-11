# Define um funcionário e mantém o salário encapsulado para controlar alterações.
class Funcionario:
    # Guarda o nome e inicializa o salário por meio do método de validação.
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = 0
        self.set_salario(salario)

    # Devolve o salário atual sem expor diretamente o atributo privado.
    def get_salario(self):
        return self.__salario

    # Atualiza o salário somente se o valor informado não for negativo.
    def set_salario(self, novo_salario):
        if novo_salario < 0:
            print("Erro: o salário não pode ser negativo.")
        else:
            self.__salario = novo_salario

    # Calcula o aumento percentual e soma o resultado ao salário atual.
    def aumentar_salario(self, percentual):
        if percentual < 0:
            print("Erro: o percentual de aumento não pode ser negativo.")
        else:
            aumento = self.__salario * (percentual / 100)
            self.__salario += aumento
            print(f"Salário aumentado em {percentual}%. Novo salário: R${self.__salario:.2f}")

    # Mostra no terminal o nome e o salário formatado do funcionário.
    def exibir_dados(self):
        print("--- Dados do Funcionário ---")
        print(f"Nome: {self.nome}")
        print(f"Salário: R${self.__salario:.2f}")

# Cria um funcionário de exemplo com salário inicial de R$ 3.000,00.
f = Funcionario("Carlos", 3000)
# Exibe os dados antes de alterar o salário.
f.exibir_dados()

# Demonstra um aumento válido e duas entradas inválidas.
f.aumentar_salario(10)       # 3000 -> 3300
f.set_salario(-500)          # Erro: o salário não pode ser negativo.
f.aumentar_salario(-5)       # Erro: o percentual de aumento não pode ser negativo.

# Consulta o salário após as operações e exibe os dados atualizados.
print(f.get_salario())       # 3300.0
f.exibir_dados()