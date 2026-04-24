from datetime import datetime


class GameLogger:
    """Singleton dizaino šablonas žaidimo rezultatų išsaugojimui."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GameLogger, cls).__new__(cls)
            cls._instance.filepath = "game_results.txt"
        return cls._instance

    def log_result(self, result: str):
        """Įrašo žaidimo rezultatą į failą."""
        with open(self.filepath, 'a', encoding='utf-8') as file:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{timestamp}] {result}\n")
