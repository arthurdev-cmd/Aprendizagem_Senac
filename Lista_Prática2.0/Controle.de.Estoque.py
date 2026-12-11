# Representa um produto e gerencia preço e quantidade em estoque.
class Produto:
    # Guarda o nome e inicializa preço e quantidade usando métodos de validação.
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.__preco = 0
        self.__quantidade = 0
        self.set_preco(preco)            # reaproveita a validação
        self.__definir_quantidade(quantidade)

    # Retorna o preço armazenado, mantendo-o encapsulado.
    def get_preco(self):
        return self.__preco

    # Altera o preço somente quando ele não é negativo.
    def set_preco(self, novo_preco):
        if novo_preco < 0:
            print("Erro: o preço não pode ser negativo.")
        else:
            self.__preco = novo_preco

    # Consulta a quantidade atual de unidades em estoque.
    def get_quantidade(self):
        return self.__quantidade

    # Define a quantidade inicial apenas se ela não for negativa.
    def __definir_quantidade(self, quantidade):
        if quantidade < 0:
            print("Erro: a quantidade não pode ser negativa.")
        else:
            self.__quantidade = quantidade

    # Acrescenta unidades ao estoque quando a quantidade é positiva.
    def adicionar_estoque(self, unidades):
        if unidades <= 0:
            print("Erro: informe uma quantidade maior que zero para adicionar.")
        else:
            self.__quantidade += unidades
            print(f"{unidades} unidade(s) adicionada(s). Estoque atual: {self.__quantidade}")

    # Remove unidades somente quando a quantidade é válida e está disponível.
    def remover_estoque(self, unidades):
        if unidades <= 0:
            print("Erro: informe uma quantidade maior que zero para remover.")
        elif unidades > self.__quantidade:
            print("Erro: estoque insuficiente.")
        else:
            self.__quantidade -= unidades
            print(f"{unidades} unidade(s) removida(s). Estoque atual: {self.__quantidade}")

    # Exibe nome, preço e quantidade atual do produto.
    def exibir_dados(self):
        print("--- Dados do Produto ---")
        print(f"Nome: {self.nome}")
        print(f"Preço: R${self.__preco:.2f}")
        print(f"Quantidade em estoque: {self.__quantidade}")


# Cria uma caneta de exemplo e exibe os dados iniciais.
p = Produto("Caneta", 2.50, 100)
p.exibir_dados()

# Demonstra operações válidas de estoque e uma remoção maior que o disponível.
p.adicionar_estoque(50)
p.remover_estoque(30)
p.remover_estoque(500)     # Erro: estoque insuficiente.

# Altera o preço para um valor válido e testa uma tentativa inválida.
p.set_preco(3.00)
p.set_preco(-1)            # Erro: o preço não pode ser negativo.

# Exibe os dados após as alterações de estoque e preço.
p.exibir_dados()