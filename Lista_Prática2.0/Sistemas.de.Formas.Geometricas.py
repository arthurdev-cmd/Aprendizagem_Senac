# Importa recursos para definir uma classe abstrata e um método obrigatório.
from abc import ABC, abstractmethod
# Importa a biblioteca matemática (disponível para cálculos geométricos).
import math


# Define a interface comum para todas as formas geométricas.
class FormaGeometrica(ABC):
    # Obriga cada forma concreta a implementar seu próprio cálculo de área.
    @abstractmethod
    def calcular_area(self):
        # Método abstrato: a implementação será fornecida pelas subclasses.
        pass


# Representa um quadrado, uma forma geométrica com todos os lados iguais.
class Quadrado(FormaGeometrica):
    # Recebe e guarda a medida do lado do quadrado.
    def __init__(self, lado):
        self.lado = lado

    # Calcula a área do quadrado elevando o lado ao quadrado.
    def calcular_area(self):
        return self.lado ** 2


# Representa um retângulo, definido por uma base e uma altura.
class Retangulo(FormaGeometrica):
    # Recebe e guarda as medidas da base e da altura.
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    # Calcula a área do retângulo multiplicando base por altura.
    def calcular_area(self):
        return self.base * self.altura


# Representa um círculo definido pela medida de seu raio.
class Circulo(FormaGeometrica):
    # Recebe e guarda a medida do raio do círculo.
    def __init__(self, raio):
        self.raio = raio

    # Calcula a área do círculo usando 3,14 como aproximação de pi.
    def calcular_area(self):
        return 3.14 * self.raio ** 2


# Cria um quadrado cujo lado mede 4 unidades.
quadrado = Quadrado(4)
# Cria um retângulo com base 5 e altura 3.
retangulo = Retangulo(5, 3)
# Cria um círculo com raio igual a 2 unidades.
circulo = Circulo(2)

# Calcula e exibe a área do quadrado.
print("Área do quadrado:", quadrado.calcular_area())
# Calcula e exibe a área do retângulo.
print("Área do retângulo:", retangulo.calcular_area())
# Calcula e exibe a área do círculo.
print("Área do círculo:", circulo.calcular_area())