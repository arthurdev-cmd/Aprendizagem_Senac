class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def calcular_preco_final(self):
        return self.preco


class ProdutoFisico(Produto):
    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.peso = peso

    def calcular_preco_final(self):
        return self.preco + (self.preco * 0.10)


class ProdutoDigital(Produto):
    def __init__(self, nome, preco, tamanho_arquivo):
        super().__init__(nome, preco)
        self.tamanho_arquivo = tamanho_arquivo

    def calcular_preco_final(self):
        return self.preco + (self.preco * 0.05)


produtos = [
    ProdutoFisico("Notebook", 3000, 2.5),
    ProdutoFisico("Livro", 50, 0.4),
    ProdutoDigital("E-book", 30, 5),
    ProdutoDigital("Curso online", 200, 1500),
]

for produto in produtos:
    print(f"{produto.nome}: R$ {produto.calcular_preco_final():.2f}")