class FormaGeometrica:
    def __init__(self, calcular_area):
        self.calcular_area = calcular_area

class Quadradro(FormaGeometrica):
    def __init__(self, area):
        super().__init__(area ** 2)

class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        super().__init__(base * altura)

class Circulo(FormaGeometrica):
    def __init__(self, raio):
        super().__init__(3.14 * raio ** 2)

print(Quadradro(2).calcular_area)
print(Retangulo(4, 2).calcular_area)
print(Circulo(3).calcular_area)

        