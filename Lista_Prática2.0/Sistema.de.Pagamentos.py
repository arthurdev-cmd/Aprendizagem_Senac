# Importa recursos para definir uma classe abstrata de pagamento.
from abc import ABC, abstractmethod


# Define um contrato comum para processamento de pagamentos.
class Pagamento(ABC):
    # Obriga as implementações concretas a processar o pagamento.
    @abstractmethod
    def processar_pagamento(self):
        pass


# Implementa o processamento de pagamento por cartão.
class PagamentoCartao(Pagamento):
    def processar_pagamento(self):
        return "Pagamento processado via Cartão."


# Implementa o processamento de pagamento por Pix.
class PagamentoPix(Pagamento):
    def processar_pagamento(self):
        return "Pagamento processado via Pix."


# Cria cada forma de pagamento, processa e exibe a mensagem retornada.
print(PagamentoCartao().processar_pagamento())
print(PagamentoPix().processar_pagamento())