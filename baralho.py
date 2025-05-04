import random
from carta import Carta  # Importa a classe Carta para criar cartas no baralho

class Baralho:
    def __init__(self):
        # Cria todas as 52 cartas (13 valores × 4 naipes)
        self.cartas = [Carta(valor, naipe) for naipe in Carta.naipes for valor in Carta.valores]
        # Ex: 2♠, 3♠, ..., A♠, 2♥, ..., A♥, etc.

        self.embaralhar()  # Embaralha automaticamente ao criar o baralho

    def embaralhar(self):
        # Mistura as cartas de forma aleatória usando random.shuffle
        random.shuffle(self.cartas)

    def distribuir(self, quantidade=1):
        # Remove e retorna a quantidade desejada de cartas do topo do baralho
        # Usa pop() para tirar as cartas de trás da lista (como se fossem do topo do baralho)
        return [self.cartas.pop() for _ in range(quantidade)]
