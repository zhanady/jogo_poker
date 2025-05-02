# mesa.py
from baralho import Baralho

class Mesa:
    def __init__(self, jogadores):
        self.jogadores = jogadores
        self.baralho = None
        self.comunitarias = []

    def nova_rodada(self):
        self.baralho = Baralho()
        self.comunitarias = []

        # Distribui 2 cartas para cada jogador
        for jogador in self.jogadores:
            jogador.receber_cartas(self.baralho.distribuir(2))

    def flop(self):
        self.comunitarias += self.baralho.distribuir(3)

    def turn(self):
        self.comunitarias += self.baralho.distribuir(1)

    def river(self):
        self.comunitarias += self.baralho.distribuir(1)

    def todas_cartas_comunitarias(self):
        return self.comunitarias
