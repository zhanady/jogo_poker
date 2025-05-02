# carta.py
class Carta:
    naipes = ['♠', '♥', '♦', '♣']
    valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    valor_numerico = {v: i for i, v in enumerate(valores, start=2)}

    def __init__(self, valor, naipe):
        self.valor = valor  # string
        self.naipe = naipe  # símbolo

    def __str__(self):
        return f'{self.valor}{self.naipe}'

    def __repr__(self):
        return str(self)

    def valor_num(self):
        return Carta.valor_numerico[self.valor]
