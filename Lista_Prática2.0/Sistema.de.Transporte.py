# Importa recursos para declarar a classe abstrata de transporte.
from abc import ABC, abstractmethod


# Define operações e dados comuns a diferentes meios de transporte.
class Transporte(ABC):
    # Guarda a quantidade de passageiros em um atributo privado.
    def __init__(self, passageiros):
        self.__passageiros = passageiros  # privado (encapsulado)

    # Retorna a quantidade de passageiros atual.
    def get_passageiros(self):
        return self.__passageiros

    # Atualiza o número de passageiros somente se não for negativo.
    def set_passageiros(self, quantidade):
        if quantidade >= 0:
            self.__passageiros = quantidade

    # Obriga cada transporte concreto a fornecer seu cálculo de tarifa.
    @abstractmethod
    def calcular_tarifa(self):
        pass

    # Obriga cada transporte concreto a descrever como inicia uma viagem.
    @abstractmethod
    def iniciar_viagem(self):
        pass


# Implementa um ônibus com tarifa fixa e mensagem própria para iniciar a viagem.
class Onibus(Transporte):
    def calcular_tarifa(self):
        return 4.50  # tarifa fixa

    def iniciar_viagem(self):
        return f"Ônibus saindo com {self.get_passageiros()} passageiros."


# Implementa um metrô com tarifa fixa e mensagem própria para iniciar a viagem.
class Metro(Transporte):
    def calcular_tarifa(self):
        return 5.00  # tarifa fixa, diferente do ônibus

    def iniciar_viagem(self):
        return f"Metrô partindo da estação com {self.get_passageiros()} passageiros."


# Implementa um táxi com tarifa composta por bandeirada e custo por quilômetro.
class Taxi(Transporte):
    # Inicializa a quantidade de passageiros e guarda a distância da corrida.
    def __init__(self, passageiros, km):
        super().__init__(passageiros)
        self.km = km

    # Soma a bandeirada ao valor variável calculado pela distância.
    def calcular_tarifa(self):
        return 5.00 + self.km * 2.50  # bandeirada + valor por km

    # Retorna a mensagem de início da corrida com o número de passageiros.
    def iniciar_viagem(self):
        return f"Táxi iniciando corrida com {self.get_passageiros()} passageiro(s)."


# Cria exemplos de ônibus, metrô e táxi com seus passageiros e distância.
transportes = [Onibus(30), Metro(200), Taxi(2, 10)]

# Exibe para cada transporte a mensagem de viagem e a tarifa calculada.
for t in transportes:
    print(t.iniciar_viagem())
    print(f"Tarifa: R$ {t.calcular_tarifa():.2f}")