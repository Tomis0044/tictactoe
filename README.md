# Tic-Tac-Toe žaidimas

Paprastas kryžiukų-nuliukų žaidimas su grafinė vartotojo sąsaja (tkinter).

## Paleidimas

```bash
python main.py
```

> Reikalingas Python 3.7+ su tkinter (įeina į standartinę biblioteką).

## Projekto struktūra

| Failas | Turinys |
|---|---|
| `main.py` | Paleidimo taškas |
| `board.py` | `Board` — lenta, laimėjimo tikrinimas |
| `players.py` | `Player` (abstrakti), `HumanPlayer` |
| `gui.py` | `TicTacToeGUI` — tkinter sąsaja |
| `logger.py` | `GameLogger` — Singleton, rezultatai į failą |

## OOP principai

- **Enkapsuliacija** — `Board.__grid` yra privatus laukas
- **Abstrakcija / paveldimumas** — `Player` → `HumanPlayer`
- **Singleton** — `GameLogger` sukuriamas vieną kartą
- **Kompozicija** — `TicTacToeGUI` turi `Board`
- **Agregacija** — `TicTacToeGUI` naudoja `Player` objektus

## Rezultatai

Žaidimo pabaigos pranešimai automatiškai išsaugomi į `game_results.txt`.
