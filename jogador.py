# jogador.py
class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.mao = []  # 2 cartas privadas
        self.melhor_mao = []  # Usada após avaliação
        self.resultado = ""  # Tipo de mão (par, trinca, etc.)
        self.fichas = 1000           # ✅ fichas iniciais
        self.ativo = True            # ✅ indica se ainda está jogando a mão

    def receber_cartas(self, cartas):
        self.mao = cartas

    def mostrar_mao(self):
        return ' '.join(str(c) for c in self.mao)
