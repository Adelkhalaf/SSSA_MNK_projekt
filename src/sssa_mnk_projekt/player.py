class Player:
    def __init__(self, name, number):
        self.name: str = name
        self.player_number: int = number

    def choose_move(self, board):
        #split_board = board.strip().split()
        spalten = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7, "i": 8, "j": 9} # 0 indexerung array spalten
        zeilen = {"1": 0, "2": 1, "3": 2, "4": 3, "5": 4, "6": 5, "7": 6, "8": 7, "9": 8, "10": 9} # 0 indexerung array zeilen
        trenen = []
        for i in board.lower(): # bunutzer eingabe in kleinbuchstaben umwandeln und aufteilen danach in zeilen und spalten umwandeln
            trenen.append(i)
        spalten_nullbasiert = spalten[trenen[1]]
        zeilen_nullbasiert = zeilen[trenen[0]]
        return zeilen_nullbasiert, spalten_nullbasiert # ruckgabe der zeilen und spalten in 0 indexerung -> (zeilen,spalten)

