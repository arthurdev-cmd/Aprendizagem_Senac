class Veiculos:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

class Carro(Veiculos):
    def __init__(self, marca, modelo, ano, portas):
        super().__init__(marca, modelo, ano)
        self.portas = portas

class Moto(Veiculos):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas

class Caminhao(Veiculos):
    def __init__(self, marca, modelo, ano, capacidade):
        super().__init__(marca, modelo, ano)
        self.capacidade = capacidade

carro1 = Carro("Honda", "Civic", 2000, 4)
moto1 = Moto("Yamaha", "XJ6", 2015, 600)
caminhao1 = Caminhao("Volvo", "FH", 2018, 20000)

def exibir_informacoes_veiculo(Veiculos):
    print("Marca: ", Veiculos.marca)
    print("Modelo: ", Veiculos.modelo)
    print("Ano: ", Veiculos.ano)

exibir_informacoes_veiculo(carro1)
exibir_informacoes_veiculo(moto1)
exibir_informacoes_veiculo(caminhao1)