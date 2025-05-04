import tkinter as tk              # Importa a biblioteca Tkinter para criar a janela principal
from gui import PokerGUI          # Importa a classe PokerGUI que implementa toda a interface e lógica do jogo

if __name__ == "__main__":        # Garante que o código só será executado se esse arquivo for o principal
    root = tk.Tk()                # Cria a janela principal da aplicação usando Tkinter
    app = PokerGUI(root)         # Cria uma instância da interface gráfica com o jogo
    root.mainloop()              # Inicia o loop principal da interface gráfica (fica aguardando eventos)
