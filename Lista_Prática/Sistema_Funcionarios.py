class Pagamento:
    def processar_pagamento(self):
        print("Processando pagamento...")

class PagamentoPix(Pagamento):
        def processar_pagamento(self):
             print("Pagamento via Pix realizado com sucesso!")

class PagamentoCartao(Pagamento):
     def processar_pagamento(self):
          print("Pagamento via Cartao realizado com sucesso!")

class PagamentoBoleto(Pagamento):
     def processar_pagamento(self):
          print("Pagamento via Boleto realizado com sucesso!")

pix = PagamentoPix()
cartao = PagamentoCartao()
boleto = PagamentoBoleto()

pix.processar_pagamento()
cartao.processar_pagamento()
boleto.processar_pagamento()
    