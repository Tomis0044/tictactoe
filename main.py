import tkinter as tk

from players import HumanPlayer
from gui import TicTacToeGUI


if __name__ == "__main__":
    root = tk.Tk()

    p1 = HumanPlayer('X', 'Žaidėjas 1')
    p2 = HumanPlayer('O', 'Žaidėjas 2')

    app = TicTacToeGUI(root, p1, p2)
    root.mainloop()
