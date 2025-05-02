# baralho.py
import random
from carta import Carta

class Baralho:
    def __init__(self):
        self.cartas = [Carta(valor, naipe) for naipe in Carta.naipes for valor in Carta.valores]
        self.embaralhar()

    def embaralhar(self):
        random.shuffle(self.cartas)

    def distribuir(self, quantidade=1):
        return [self.cartas.pop() for _ in range(quantidade)]
