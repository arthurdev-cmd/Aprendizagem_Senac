class animal:
    def __init__(self, nome):
        self.nome = nome

    def comer(self):
        print(f"{self.nome} está se alimentando.")

        
class cachorro(animal):
    def latir(self):
        print("au au")

class gato(animal):
    def miar(self):
        print("Miau!")


cachorro = cachorro("Pluto")
gato = gato("Tomas")

cachorro.comer()
cachorro.latir()

gato.comer()
gato.miar()