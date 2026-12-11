class animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} está emitindo um som feroz!")


class cachorro(animal):
    def emitir_som(self):
        print(f"{self.nome}: au au au au!")


class gato(animal):
    def emitir_som(self):
        print(f"{self.nome}: Miau Miau Miau Miau!")


class papagaio(animal):
    def emitir_som(self):
        print(f"{self.nome}: Fecha a pooooooorrrtaaaaaaaaa!")


DrDolittle = [cachorro("Pluto"), gato("Tomas"), papagaio("Loro")]

for animal in DrDolittle:
    animal.emitir_som()