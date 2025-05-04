import itertools  # Usado para gerar todas as combinações possíveis de 5 cartas entre as 7 disponíveis
from carta import Carta  # Importa a classe Carta para acessar valor_num()

class PokerHandEvaluator:
    # Dicionário que define a força de cada tipo de mão
    rankings = {
        'High Card': 1,
        'Pair': 2,
        'Two Pair': 3,
        'Three of a Kind': 4,
        'Straight': 5,
        'Flush': 6,
        'Full House': 7,
        'Four of a Kind': 8,
        'Straight Flush': 9,
        'Royal Flush': 10
    }

    @staticmethod
    def avaliar_mao(mao, comunitarias):
        # Recebe as 2 cartas do jogador + 5 comunitárias
        cartas = mao + comunitarias

        melhores = None           # Melhores 5 cartas encontradas
        melhor_rank = 0           # Ranking mais alto encontrado
        melhor_nome = ""          # Nome da jogada correspondente

        # Gera todas as combinações possíveis de 5 cartas entre as 7 disponíveis
        for combinacao in itertools.combinations(cartas, 5):
            nome, rank = PokerHandEvaluator.avaliar_cinco_cartas(list(combinacao))
            if rank > melhor_rank:
                melhor_rank = rank
                melhor_nome = nome
                melhores = combinacao  # Guarda essa combinação como a melhor

        return melhor_nome, melhores  # Retorna o nome e as 5 melhores cartas da jogada

    @staticmethod
    def avaliar_cinco_cartas(cartas):
        # Avalia a força de uma combinação específica de 5 cartas

        valores = [c.valor for c in cartas]         # Lista dos valores (ex: ['K', 'K', '2', '2', '5'])
        naipes = [c.naipe for c in cartas]          # Lista dos naipes
        nums = sorted([c.valor_num() for c in cartas], reverse=True)  # Valores numéricos, ordenados
        contagem = {v: valores.count(v) for v in set(valores)}  # Frequência de cada valor

        is_flush = len(set(naipes)) == 1             # Todas as cartas têm o mesmo naipe?
        is_straight = PokerHandEvaluator.verificar_sequencia(nums)  # Os valores são consecutivos?

        # Verifica cada tipo de jogada pela ordem da mais forte para a mais fraca
        if is_straight and is_flush:
            if nums[0] == 14:  # A, K, Q, J, 10
                return 'Royal Flush', PokerHandEvaluator.rankings['Royal Flush']
            return 'Straight Flush', PokerHandEvaluator.rankings['Straight Flush']
        elif 4 in contagem.values():
            return 'Four of a Kind', PokerHandEvaluator.rankings['Four of a Kind']
        elif 3 in contagem.values() and 2 in contagem.values():
            return 'Full House', PokerHandEvaluator.rankings['Full House']
        elif is_flush:
            return 'Flush', PokerHandEvaluator.rankings['Flush']
        elif is_straight:
            return 'Straight', PokerHandEvaluator.rankings['Straight']
        elif 3 in contagem.values():
            return 'Three of a Kind', PokerHandEvaluator.rankings['Three of a Kind']
        elif list(contagem.values()).count(2) == 2:
            return 'Two Pair', PokerHandEvaluator.rankings['Two Pair']
        elif 2 in contagem.values():
            return 'Pair', PokerHandEvaluator.rankings['Pair']
        else:
            return 'High Card', PokerHandEvaluator.rankings['High Card']  # Nenhuma combinação relevante

    @staticmethod
    def verificar_sequencia(nums):
        # Verifica se os números representam uma sequência de 5 valores consecutivos

        nums = sorted(set(nums), reverse=True)  # Remove duplicatas e ordena
        if len(nums) < 5:
            return False

        # Verifica sequências decrescentes normais (ex: 9-8-7-6-5)
        for i in range(len(nums) - 4):
            if nums[i] - nums[i+4] == 4:
                return True

        # Verifica sequência especial A-2-3-4-5 (o Ás vale como 1 nesse caso)
        if set([14, 2, 3, 4, 5]).issubset(nums):
            return True

        return False  # Não é sequência
