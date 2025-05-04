class Carta:
    # Lista com os 4 naipes possíveis de um baralho
    naipes = ['♠', '♥', '♦', '♣']

    # Lista com os valores possíveis de cartas (de 2 a Ás)
    valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    # Dicionário que associa cada valor de carta a um número (útil para comparar cartas)
    valor_numerico = {v: i for i, v in enumerate(valores, start=2)}
    # Ex: {'2': 2, '3': 3, ..., 'J': 11, 'Q': 12, 'K': 13, 'A': 14}

    def __init__(self, valor, naipe):
        # Construtor: define valor (ex: 'A') e naipe (ex: '♠') da carta
        self.valor = valor  # string representando o valor da carta
        self.naipe = naipe  # símbolo do naipe

    def __str__(self):
        # Representação como string: usada quando imprimir com print()
        return f'{self.valor}{self.naipe}'
        # Exemplo: "A♠"

    def __repr__(self):
        # Representação padrão da carta (útil em listas, debug, etc)
        return str(self)

    def valor_num(self):
        # Retorna o valor numérico da carta (para comparação entre cartas)
        return Carta.valor_numerico[self.valor]
        # Exemplo: 'Q' retorna 12
