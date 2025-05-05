import tkinter as tk  # Biblioteca para interfaces graficas
from PIL import Image, ImageTk  # Para manipular imagens
import os  # Para acessar arquivos locais

from mesa import Mesa  # Classe que gerencia baralho e cartas comunitarias
from jogador import Jogador  # Classe que representa um jogador individual
from avaliador import PokerHandEvaluator  # Avaliador de mãos de poker

class PokerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Texas Hold'em Poker")
        self.root.resizable(False, False)  # Desabilita redimensionamento da janela

        # Inicializa os jogadores (1 humano + 2 bots)
        self.jogadores = [Jogador("Você")] + [Jogador(f"Bot {i}") for i in range(1, 3)]
        self.mesa = Mesa(self.jogadores)  # Cria a mesa com os jogadores
        self.imagens_cartas = {}  # Armazena imagens carregadas para evitar carregamento duplicado
        self.pot = 0  # Total de fichas no pote
        self.fase = 0  # 0 = pre-flop, 1 = flop, 2 = turn, 3 = river
        self.aposta_atual = 0  # A maior aposta atual
        self.apostas_rodada = {}  # Armazena quanto cada jogador já apostou na rodada

        # Canvas principal para desenhar tudo
        self.canvas = tk.Canvas(root, width=800, height=600)
        self.canvas.pack()

        # Imagem de fundo
        self.background_image = ImageTk.PhotoImage(Image.open("assets/background.jpg").resize((800, 600)))
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.background_image)

        # Cria botões
        self.frame_botoes = tk.Frame(root, bg="")
        self.btn_nova = tk.Button(self.frame_botoes, text="Nova Mão", command=self.nova_mao)
        self.btn_check = tk.Button(self.frame_botoes, text="Check", command=self.check, state='disabled')
        self.btn_raise = tk.Button(self.frame_botoes, text="Raise (+100)", command=self.raise_aposta, state='disabled')
        self.btn_fold = tk.Button(self.frame_botoes, text="Fold", command=self.fold, state='disabled')
        self.btn_resultado = tk.Button(self.frame_botoes, text="Mostrar Resultado", command=self.mostrar_resultado, state='disabled')

        # Empacota os botões horizontalmente
        for btn in [self.btn_nova, self.btn_check, self.btn_raise, self.btn_fold, self.btn_resultado]:
            btn.pack(side=tk.LEFT, padx=5, pady=5)

        self.canvas.create_window(400, 500, window=self.frame_botoes)  # Adiciona os botões ao canvas

        # Label do resultado final
        self.lbl_resultado = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#2e8b57", fg="white", takefocus=0)
        self.resultado_widget = self.canvas.create_window(400, 360, window=self.lbl_resultado)
        self.canvas.itemconfigure(self.resultado_widget, state='hidden')

        # Label do pote
        self.lbl_pot = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="gold", fg="black")
        self.pot_widget = self.canvas.create_window(400, 180, window=self.lbl_pot)

        # Label de fichas do jogador humano
        self.lbl_fichas = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#2e8b57", fg="white")
        self.canvas.create_window(100, 560, window=self.lbl_fichas)

        self.redesenhar()  # Atualiza a interface inicial

    def naipe_letra(self, naipe):
        # Converte símbolo do naipe para letra usada nos arquivos das imagens
        return {'♠': 'S', '♥': 'H', '♦': 'D', '♣': 'C'}[naipe]

    def carregar_imagem_carta(self, carta):
        # Carrega a imagem correspondente à carta e armazena em cache
        try:
            nome = f"{carta.valor}{self.naipe_letra(carta.naipe)}"
            if nome not in self.imagens_cartas:
                caminho = os.path.join("assets", f"{nome}.jpg")
                img = Image.open(caminho).resize((70, 100))
                self.imagens_cartas[nome] = ImageTk.PhotoImage(img)
            return self.imagens_cartas[nome]
        except Exception as e:
            print(f"Erro ao carregar {carta}: {e}")
            return None

    def nova_mao(self):
        # Inicia uma nova rodada de poker
        self.pot = 0
        self.fase = 0
        self.aposta_atual = 0
        self.apostas_rodada = {}
        for j in self.jogadores:
            j.ativo = True
        self.mesa.nova_rodada()
        self.lbl_resultado.config(text="")
        self.canvas.itemconfigure(self.resultado_widget, state='hidden')
        self.btn_check.config(state='normal')
        self.btn_raise.config(state='normal')
        self.btn_fold.config(state='normal')
        self.btn_resultado.config(state='disabled')
        self.redesenhar()

    def check(self):
        # Verifica se o jogador pode dar check
        jogador = self.jogadores[0]
        valor_apostado = self.apostas_rodada.get(jogador.nome, 0)
        if valor_apostado < self.aposta_atual:
            return  # Não pode dar check se não igualou a aposta
        self.bot_play()
        self.avancar_fase()

    def raise_aposta(self):
        # Jogador aumenta a aposta atual
        jogador = self.jogadores[0]
        valor_apostado = self.apostas_rodada.get(jogador.nome, 0)
        diferenca = self.aposta_atual - valor_apostado + 100
        if jogador.fichas >= diferenca:
            jogador.fichas -= diferenca
            self.pot += diferenca
            self.aposta_atual = valor_apostado + diferenca
            self.apostas_rodada[jogador.nome] = self.aposta_atual
        self.bot_play()
        self.avancar_fase()

    def fold(self):
        # Jogador desiste da rodada
        self.jogadores[0].ativo = False
        self.bot_play()
        self.avancar_fase()

    def bot_play(self):
        # Bots decidem se vão pagar ou desistir
        for bot in self.jogadores[1:]:
            if not bot.ativo:
                continue
            valor_apostado = self.apostas_rodada.get(bot.nome, 0)
            diferenca = self.aposta_atual - valor_apostado
            if bot.fichas >= diferenca:
                bot.fichas -= diferenca
                self.pot += diferenca
                self.apostas_rodada[bot.nome] = self.aposta_atual
            else:
                bot.ativo = False

    def avancar_fase(self):
        # Passa para a próxima fase do jogo
        if self.fase == 0:
            self.mesa.flop()
        elif self.fase == 1:
            self.mesa.turn()
        elif self.fase == 2:
            self.mesa.river()

        self.fase += 1
        if self.fase > 2:
            self.btn_check.config(state='disabled')
            self.btn_raise.config(state='disabled')
            self.btn_fold.config(state='disabled')
            self.btn_resultado.config(state='normal')
        self.redesenhar()

    def mostrar_resultado(self):
        ativos = [j for j in self.jogadores if j.ativo]

        if len(ativos) == 1:
            vencedor = ativos[0]
            tipo = "sem disputa"
        else:
            comunitarias = self.mesa.todas_cartas_comunitarias()
            melhor_rank = -1
            vencedor = None
            tipo = ""

            for j in ativos:
                if len(j.mao) < 2:
                    continue
                tipo_jogada, melhores = PokerHandEvaluator.avaliar_mao(j.mao, comunitarias)
                if not tipo_jogada:
                    continue
                j.resultado = tipo_jogada
                rank = PokerHandEvaluator.rankings.get(tipo_jogada, 0)
                if rank > melhor_rank:
                    melhor_rank = rank
                    vencedor = j
                    tipo = tipo_jogada

            if not vencedor:
                vencedor = ativos[0]
                tipo = "desconhecido"

        vencedor.fichas += self.pot

        # Mostrar todas as mãos dos jogadores ativos
        resultado_texto = f"🏆 {vencedor.nome} venceu com {tipo} e ganhou {self.pot} fichas!\n\n"
        for j in ativos:
            resultado_texto += f"{j.nome}: {j.mostrar_mao()} → {j.resultado}\n"

        self.lbl_resultado.config(text=resultado_texto)
        self.canvas.itemconfigure(self.resultado_widget, state='normal')
        self.pot = 0
        self.btn_resultado.config(state='disabled')
        self.redesenhar()


    def redesenhar(self):
        # Atualiza graficamente o estado atual do jogo
        self.canvas.delete("mao")
        self.canvas.delete("comunitaria")
        self.canvas.delete("bots")
        self.lbl_pot.config(text=f"Pot: {self.pot} fichas")
        self.lbl_fichas.config(text=f"{self.jogadores[0].nome}: {self.jogadores[0].fichas} fichas")

        # Mão do jogador
        cartas_mao = self.jogadores[0].mao
        x_inicio_mao = 300
        for i, carta in enumerate(cartas_mao):
            img = self.carregar_imagem_carta(carta)
            if img and self.jogadores[0].ativo:
                self.canvas.create_image(x_inicio_mao + i * 80, 420, image=img, tags="mao")

        # Cartas comunitárias
        cartas_mesa = self.mesa.todas_cartas_comunitarias()
        x_inicio_comunitarias = 200
        for i, carta in enumerate(cartas_mesa):
            img = self.carregar_imagem_carta(carta)
            if img:
                self.canvas.create_image(x_inicio_comunitarias + i * 80, 240, image=img, tags="comunitaria")

        # Cartas dos bots viradas para baixo
        try:
            verso = self.imagens_cartas['back']
        except:
            back_img = Image.open("assets/back.png").resize((70, 100))
            verso = ImageTk.PhotoImage(back_img)
            self.imagens_cartas['back'] = verso

        x_bot = 250
        for i, bot in enumerate(self.jogadores[1:]):
            if not bot.ativo:
                continue
            self.canvas.create_image(x_bot + i * 180, 60, image=verso, tags="bots")
            self.canvas.create_image(x_bot + 40 + i * 180, 60, image=verso, tags="bots")
            self.canvas.create_text(x_bot + 20 + i * 180, 20, text=f"{bot.nome} ({bot.fichas})", fill="white", font=("Arial", 10, "bold"), tags="bots")
