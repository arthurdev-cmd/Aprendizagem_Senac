# Importa recursos para declarar uma classe abstrata e um método obrigatório.
from abc import ABC, abstractmethod


# Representa um produto e gerencia preço e quantidade disponível.
class Produto:
    # Guarda o nome e os valores iniciais de preço e estoque.
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco      # privado (encapsulado)
        self.__estoque = estoque  # privado (encapsulado)

    # Retorna o preço sem expor diretamente o atributo privado.
    def get_preco(self):
        return self.__preco

    # Retorna a quantidade atualmente disponível em estoque.
    def get_estoque(self):
        return self.__estoque

    # Acrescenta unidades ao estoque somente se a quantidade for positiva.
    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__estoque += quantidade

    # Remove unidades se a quantidade for positiva e estiver disponível.
    def remover_estoque(self, quantidade):
        if 0 < quantidade <= self.__estoque:
            self.__estoque -= quantidade
            return True
        return False


# Define o contrato para formas concretas de pagamento.
class MetodoPagamento(ABC):
    # Obriga cada forma de pagamento a implementar a operação de pagar.
    @abstractmethod
    def pagar(self, valor):
        pass


# Implementa o pagamento de uma compra com cartão de crédito.
class CartaoCredito(MetodoPagamento):
    def pagar(self, valor):
        return f"R$ {valor:.2f} pagos no Cartão de Crédito."


# Implementa o pagamento de uma compra por Pix.
class Pix(MetodoPagamento):
    def pagar(self, valor):
        return f"R$ {valor:.2f} pagos via Pix."


# Implementa a geração de um boleto com o valor da compra.
class Boleto(MetodoPagamento):
    def pagar(self, valor):
        return f"Boleto de R$ {valor:.2f} gerado."


# Reúne produto, quantidade e forma de pagamento para concluir uma compra.
class Compra:
    # Guarda os dados necessários para finalizar a compra.
    def __init__(self, produto, quantidade, metodo_pagamento):
        self.produto = produto
        self.quantidade = quantidade
        self.metodo_pagamento = metodo_pagamento

    # Reserva o estoque, calcula o total e processa o pagamento escolhido.
    def finalizar(self):
        if not self.produto.remover_estoque(self.quantidade):
            return f"Estoque insuficiente de '{self.produto.nome}'."
        total = self.produto.get_preco() * self.quantidade
        return self.metodo_pagamento.pagar(total)


# Cria uma caneta de exemplo com preço unitário e dez unidades em estoque.
caneta = Produto("Caneta", 2.50, 10)

# Demonstra compras com diferentes formas de pagamento e uma falta de estoque.
print(Compra(caneta, 4, Pix()).finalizar())
print(Compra(caneta, 3, CartaoCredito()).finalizar())
print(Compra(caneta, 2, Boleto()).finalizar())
print(Compra(caneta, 5, Pix()).finalizar())  # só sobrou 1
# Consulta a quantidade restante depois das tentativas de compra.
print("Estoque final:", caneta.get_estoque())