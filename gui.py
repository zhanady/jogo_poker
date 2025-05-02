# gui.py
import tkinter as tk
from PIL import Image, ImageTk
import os

from mesa import Mesa
from jogador import Jogador
from avaliador import PokerHandEvaluator

class PokerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Texas Hold'em Poker")
        self.root.resizable(False, False)

        self.jogadores = [Jogador("Você")] + [Jogador(f"Bot {i}") for i in range(1, 3)]
        self.mesa = Mesa(self.jogadores)
        self.imagens_cartas = {}

        # Canvas principal
        self.canvas = tk.Canvas(root, width=800, height=600)
        self.canvas.pack()

        # ✅ Fundo — carregado uma vez e nunca mais redesenhado
        self.background_image = ImageTk.PhotoImage(Image.open("assets/background.jpg").resize((800, 600)))
        self.canvas_bg = self.canvas.create_image(0, 0, anchor=tk.NW, image=self.background_image)

        # Botões
        self.frame_botoes = tk.Frame(root, bg="#2e8b57")
        self.btn_nova = tk.Button(self.frame_botoes, text="Nova Mão", command=self.nova_mao)
        self.btn_flop = tk.Button(self.frame_botoes, text="Flop", command=self.revelar_flop, state='disabled')
        self.btn_turn = tk.Button(self.frame_botoes, text="Turn", command=self.revelar_turn, state='disabled')
        self.btn_river = tk.Button(self.frame_botoes, text="River", command=self.revelar_river, state='disabled')
        self.btn_resultado = tk.Button(self.frame_botoes, text="Resultado", command=self.mostrar_resultado, state='disabled')

        for btn in [self.btn_nova, self.btn_flop, self.btn_turn, self.btn_river, self.btn_resultado]:
            btn.pack(side=tk.LEFT, padx=5, pady=5)

        # Inserir no canvas
        self.canvas.create_window(400, 500, window=self.frame_botoes)


        # Resultado final (inicialmente invisível)
        self.lbl_resultado = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#2e8b57", fg="white", takefocus=0)
        self.resultado_widget = self.canvas.create_window(400, 360, window=self.lbl_resultado)
        self.canvas.itemconfigure(self.resultado_widget, state='hidden')  # oculto inicialmente


    def naipe_letra(self, naipe):
        return {'♠': 'S', '♥': 'H', '♦': 'D', '♣': 'C'}[naipe]

    def carregar_imagem_carta(self, carta):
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
        self.mesa.nova_rodada()
        self.lbl_resultado.config(text="")
        self.btn_flop.config(state='normal')
        self.btn_turn.config(state='disabled')
        self.btn_river.config(state='disabled')
        self.btn_resultado.config(state='disabled')
        self.redesenhar()

    def revelar_flop(self):
        self.mesa.flop()
        self.btn_flop.config(state='disabled')
        self.btn_turn.config(state='normal')
        self.redesenhar()

    def revelar_turn(self):
        self.mesa.turn()
        self.btn_turn.config(state='disabled')
        self.btn_river.config(state='normal')
        self.redesenhar()

    def revelar_river(self):
        self.mesa.river()
        self.btn_river.config(state='disabled')
        self.btn_resultado.config(state='normal')
        self.redesenhar()

    def mostrar_resultado(self):
        comunitarias = self.mesa.todas_cartas_comunitarias()
        resultado_final = ""
        melhor_rank = -1
        vencedor = None

        for jogador in self.jogadores:
            tipo, melhores = PokerHandEvaluator.avaliar_mao(jogador.mao, comunitarias)
            jogador.melhor_mao = melhores
            jogador.resultado = tipo
            resultado_final += f"{jogador.nome}: {tipo} com {', '.join(str(c) for c in melhores)}\n"
            rank = PokerHandEvaluator.rankings[tipo]
            if rank > melhor_rank:
                melhor_rank = rank
                vencedor = jogador

        resultado_final += f"\n🏆 Vencedor: {vencedor.nome} com {vencedor.resultado}!"
        self.lbl_resultado.config(text=resultado_final)
        self.canvas.itemconfigure(self.resultado_widget, state='normal')  # exibe o texto

    def redesenhar(self):
        self.canvas.delete("mao")
        self.canvas.delete("comunitaria")
        self.canvas.delete("bots")

        # Mão do jogador
        cartas_mao = self.jogadores[0].mao
        x_inicio_mao = 300
        for i, carta in enumerate(cartas_mao):
            img = self.carregar_imagem_carta(carta)
            if img:
                self.canvas.create_image(x_inicio_mao + i * 80, 420, image=img, tags="mao")

        # Cartas comunitárias (centro)
        cartas_mesa = self.mesa.todas_cartas_comunitarias()
        x_inicio_comunitarias = 200
        for i, carta in enumerate(cartas_mesa):
            img = self.carregar_imagem_carta(carta)
            if img:
                self.canvas.create_image(x_inicio_comunitarias + i * 80, 240, image=img, tags="comunitaria")

        # Cartas dos bots (viradas)
        try:
            verso = self.imagens_cartas['back']
        except:
            back_img = Image.open("assets/back.png").resize((70, 100))
            verso = ImageTk.PhotoImage(back_img)
            self.imagens_cartas['back'] = verso

        x_bot = 250
        for i, bot in enumerate(self.jogadores[1:]):
            # Duas cartas viradas
            self.canvas.create_image(x_bot + i * 180, 60, image=verso, tags="bots")
            self.canvas.create_image(x_bot + 40 + i * 180, 60, image=verso, tags="bots")
            # Nome do bot
            self.canvas.create_text(x_bot + 20 + i * 180, 20, text=bot.nome, fill="white", font=("Arial", 10, "bold"), tags="bots")
