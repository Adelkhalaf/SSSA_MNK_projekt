from board import Board

class Game:
    def __init__(self, m, n, k, player1, player2):
        self.m = int(m)
        self.n = int(n)
        self.k = int(k)
        self.player1 = player1
        self.player2 = player2
        if min(self.m, self.n, self.k) <= 0:
            raise ValueError("m, n und k müssen positiv sein.")
        if self.k > max(self.m, self.n):
            raise ValueError("k ist zu groß für das Spielfeld.")
        self.board = Board(self.m, self.n, self.k)

    def start(self):
        print(f"Herzlich willkommen zum Mnk-Spiel. Gespielt wird auf einem {self.m} x {self.n} Board,"
              f" und es benötigt {self.k} in einer Reihe um zu gewinnen")
        self.board.display()
        ergebnis = self.game_loop()
        if ergebnis == 1:
            print(f"{self.player1.name} hat das Spiel gewonnen.")
        elif ergebnis == 2:
            print(f"{self.player2.name} hat das Spiel gewonnen.")
        else:
            print("Dieses Spiel ist unentschieden ausgegangen.")
        return ergebnis


    def game_loop(self):
        aktueller_spieler = self.player1
        spielzug = 0
        while True:
            row, col = aktueller_spieler.choose_move(self.board)
            self.board.place(row, col, aktueller_spieler.player_number)
            self.board.display()
            gewinner = self.board.winner()
            if gewinner is not None:
                return gewinner
            if aktueller_spieler is self.player1:
                aktueller_spieler = self.player2
            else:
                aktueller_spieler = self.player1
            spielzug += 1
            if spielzug >= (self.m * self.n):
                return 0
    

