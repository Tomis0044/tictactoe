class Board:
    """Lentos klasė su žaidimo logika, atskirta nuo GUI."""

    def __init__(self):
        self.__grid = [' ' for _ in range(9)]

    def get_grid(self):
        return self.__grid.copy()

    def update(self, position: int, symbol: str) -> bool:
        if 0 <= position <= 8 and self.__grid[position] == ' ':
            self.__grid[position] = symbol
            return True
        return False

    def check_winner(self, symbol: str) -> bool:
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Eilutės
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Stulpeliai
            (0, 4, 8), (2, 4, 6),              # Įstrižainės
        ]
        for combo in winning_combinations:
            if all(self.__grid[i] == symbol for i in combo):
                return True
        return False

    def is_full(self) -> bool:
        return ' ' not in self.__grid
