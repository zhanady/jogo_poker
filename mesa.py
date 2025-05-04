from baralho import Baralho  # Importa a classe Baralho para manipular as cartas

class Mesa:
    def __init__(self, jogadores):
        self.jogadores = jogadores  # Lista de objetos Jogador participantes da partida
        self.baralho = None         # O baralho será criado a cada nova rodada
        self.comunitarias = []      # Lista com as cartas comunitárias (flop, turn, river)

    def nova_rodada(self):
        # Inicia uma nova rodada:
        # - Cria um novo baralho (embaralhado automaticamente)
        # - Limpa as cartas comunitárias
        self.baralho = Baralho()
        self.comunitarias = []

        # Distribui 2 cartas privadas para cada jogador da mesa
        for jogador in self.jogadores:
            jogador.receber_cartas(self.baralho.distribuir(2))

    def flop(self):
        # Revela as 3 primeiras cartas comunitárias (fase flop)
        self.comunitarias += self.baralho.distribuir(3)

    def turn(self):
        # Revela a 4ª carta comunitária (fase turn)
        self.comunitarias += self.baralho.distribuir(1)

    def river(self):
        # Revela a 5ª e última carta comunitária (fase river)
        self.comunitarias += self.baralho.distribuir(1)

    def todas_cartas_comunitarias(self):
        # Retorna a lista atual de cartas comunitárias reveladas
        return self.comunitarias
