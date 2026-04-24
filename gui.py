import tkinter as tk
from tkinter import messagebox

from board import Board
from players import Player
from logger import GameLogger


class TicTacToeGUI:
    """Pagrindinė GUI klasė, kuri sujungia visus elementus."""

    def __init__(self, root: tk.Tk, player1: Player, player2: Player):
        self.root = root
        self.root.title("Tic-Tac-Toe Žaidimas")

        self.board = Board()            # Kompozicija
        self.player1 = player1          # Agregacija
        self.player2 = player2
        self.current_player = self.player1
        self.logger = GameLogger()

        self.buttons = []
        self._build_gui()

    def _build_gui(self):
        """Sukuria vartotojo sąsajos elementus."""
        self.info_label = tk.Label(
            self.root,
            text=f"Eilė: {self.current_player.name} ({self.current_player.symbol})",
            font=('Helvetica', 14, 'bold'),
        )
        self.info_label.grid(row=0, column=0, columnspan=3, pady=10)

        for i in range(9):
            btn = tk.Button(
                self.root,
                text=' ',
                font=('Helvetica', 24, 'bold'),
                width=5,
                height=2,
                command=lambda idx=i: self.make_move(idx),
            )
            btn.grid(row=(i // 3) + 1, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

    def make_move(self, index: int):
        """Logika, kai paspaudžiamas lentos mygtukas."""
        if self.board.update(index, self.current_player.symbol):
            self.buttons[index].config(text=self.current_player.symbol)

            if self.board.check_winner(self.current_player.symbol):
                self.end_game(f"Laimėjo {self.current_player.name} ({self.current_player.symbol})!")
            elif self.board.is_full():
                self.end_game("Lygiosios!")
            else:
                self.switch_player()

    def switch_player(self):
        """Pakeičia žaidėją ir atnaujina užrašą."""
        self.current_player = (
            self.player2 if self.current_player == self.player1 else self.player1
        )
        self.info_label.config(
            text=f"Eilė: {self.current_player.name} ({self.current_player.symbol})"
        )

    def end_game(self, message: str):
        """Baigia žaidimą, parodo pranešimą ir įrašo rezultatą."""
        messagebox.showinfo("Žaidimo pabaiga", message)
        self.logger.log_result(message)

        if messagebox.askyesno("Naujas žaidimas", "Ar norite žaisti dar kartą?"):
            self.reset_game()
        else:
            self.root.destroy()

    def reset_game(self):
        """Išvalo lentą naujam žaidimui."""
        self.board = Board()
        self.current_player = self.player1
        self.info_label.config(
            text=f"Eilė: {self.current_player.name} ({self.current_player.symbol})"
        )
        for btn in self.buttons:
            btn.config(text=' ')
