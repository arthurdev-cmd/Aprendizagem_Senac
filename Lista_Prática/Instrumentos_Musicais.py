class Instrumento:
    def tocar(self):
        print("Tocando um instrumento...")

class Violao(Instrumento):
    def tocar(self):
        print("Violão: dedilhando as cordas")

class Piano(Instrumento):
    def tocar(self):
        print("Piano: pressionando as teclas")

class Bateria(Instrumento):
    def tocar(self):
        print("Bateria: batendo nos tambores e pratos")


instrumentos = [Violao(), Piano(), Bateria()]

for instrumento in instrumentos:
    instrumento.tocar()