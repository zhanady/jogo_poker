class Jogador:
    def __init__(self, nome):
        self.nome = nome              # Nome do jogador (ex: "Você", "Bot 1")
        self.mao = []                 # Lista de 2 cartas que o jogador recebe (privadas)
        self.melhor_mao = []         # Armazena a melhor combinação de 5 cartas após avaliação
        self.resultado = ""          # Texto descritivo do tipo da mão (ex: "Par", "Straight")
        self.fichas = 1000           # Total de fichas (inicia com 1000 por padrão)
        self.ativo = True            # Se está ativo na rodada (False se deu fold)

    def receber_cartas(self, cartas):
        # Define as duas cartas iniciais recebidas do baralho
        self.mao = cartas

    def mostrar_mao(self):
        # Retorna a mão como string, ex: "K♣ 10♥"
        return ' '.join(str(c) for c in self.mao)
