import abc


class Player(abc.ABC):
    """Abstrakti bazinė žaidėjo klasė."""

    def __init__(self, symbol: str, name: str):
        self.symbol = symbol
        self.name = name


class HumanPlayer(Player):
    """Žmogaus žaidėjas. Ėjimai valdomi per GUI mygtukų paspaudimus."""
    pass
