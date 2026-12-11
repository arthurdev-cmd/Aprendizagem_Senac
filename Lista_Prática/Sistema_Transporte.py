class Transporte:
    def __init__(self, capacidade, velocidade_maxima):
        self.capacidade = capacidade
        self.velocidade_maxima = velocidade_maxima

    def iniciar_viagem(self):
        print("Iniciando viagem...")


class Onibus(Transporte):
    def iniciar_viagem(self):
        print(f"Ônibus saindo da rodoviária com {self.capacidade} lugares, até {self.velocidade_maxima} km/h.")


class Aviao(Transporte):
    def iniciar_viagem(self):
        print(f"Avião decolando com {self.capacidade} passageiros, até {self.velocidade_maxima} km/h.")


class Navio(Transporte):
    def iniciar_viagem(self):
        print(f"Navio zarpando do porto com {self.capacidade} passageiros, até {self.velocidade_maxima} km/h.")


def realizar_viagem(transporte):
    transporte.iniciar_viagem()


onibus = Onibus(40, 110)
aviao = Aviao(180, 900)
navio = Navio(2000, 40)

realizar_viagem(onibus)
realizar_viagem(aviao)
realizar_viagem(navio)