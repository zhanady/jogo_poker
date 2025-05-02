# avaliador.py
import itertools
from carta import Carta

class PokerHandEvaluator:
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
        cartas = mao + comunitarias
        melhores = None
        melhor_rank = 0
        melhor_nome = ""

        for combinacao in itertools.combinations(cartas, 5):
            nome, rank = PokerHandEvaluator.avaliar_cinco_cartas(list(combinacao))
            if rank > melhor_rank:
                melhor_rank = rank
                melhor_nome = nome
                melhores = combinacao

        return melhor_nome, melhores

    @staticmethod
    def avaliar_cinco_cartas(cartas):
        valores = [c.valor for c in cartas]
        naipes = [c.naipe for c in cartas]
        nums = sorted([c.valor_num() for c in cartas], reverse=True)
        contagem = {v: valores.count(v) for v in set(valores)}

        is_flush = len(set(naipes)) == 1
        is_straight = PokerHandEvaluator.verificar_sequencia(nums)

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
            return 'High Card', PokerHandEvaluator.rankings['High Card']

    @staticmethod
    def verificar_sequencia(nums):
        nums = sorted(set(nums), reverse=True)
        if len(nums) < 5:
            return False
        for i in range(len(nums) - 4):
            if nums[i] - nums[i+4] == 4:
                return True
        # Verifica sequência baixa: A-2-3-4-5
        if set([14, 2, 3, 4, 5]).issubset(nums):
            return True
        return False
