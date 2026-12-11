# Importa a classe-base abstrata e o decorador para métodos obrigatórios.
from abc import ABC, abstractmethod


# Define as operações comuns a veículos, sem permitir criar um veículo genérico.
class Veiculo(ABC):                      # classe abstrata (herda de ABC)
    # Guarda o modelo e inicia o veículo no estado desligado.
    def __init__(self, modelo):
        self.modelo = modelo
        self.ligado = False

    # Liga o veículo e informa se ele já estava ligado.
    def ligar(self):                     # método concreto
        if self.ligado:
            print(f"{self.modelo} já está ligado.")
        else:
            self.ligado = True
            print(f"{self.modelo} ligado.")

    # Desliga o veículo e informa se ele já estava desligado.
    def desligar(self):                  # método concreto
        if not self.ligado:
            print(f"{self.modelo} já está desligado.")
        else:
            self.ligado = False
            print(f"{self.modelo} desligado.")

    # Exige que cada tipo concreto de veículo descreva como se move.
    @abstractmethod                      # método abstrato: as filhas são obrigadas a implementar
    def mover(self):
        pass


# Implementa o movimento específico de um carro.
class Carro(Veiculo):
    def mover(self):
        print(f"O carro {self.modelo} está andando sobre quatro rodas.")


# Implementa o movimento específico de uma moto.
class Moto(Veiculo):
    def mover(self):
        print(f"A moto {self.modelo} está andando sobre duas rodas.")


# Cria exemplos concretos de carro e moto.
carro = Carro("Civic")
moto = Moto("CG 160")

# Demonstra as operações de ligar, mover e desligar o carro.
carro.ligar()
carro.mover()
carro.desligar()

# Demonstra as mesmas operações para a moto.
moto.ligar()
moto.mover()
moto.desligar()

# A classe abstrata não pode ser instanciada diretamente.
# v = Veiculo("Genérico")   # TypeError: não dá para instanciar classe abstrata