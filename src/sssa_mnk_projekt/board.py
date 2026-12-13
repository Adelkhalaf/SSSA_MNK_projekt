import numpy as np

class Board:
    def __init__(self, m: int, n: int, k: int):
        try: #Die Fehler müssen im Code der das hier verwendet abgefangen werden, sonst stürzt Programm ab
            self.m = int(m)
        except (TypeError, ValueError):
            raise TypeError("Ungültige Eingabe, m muss ein int sein")
        try:
            self.n = int(n)
        except (TypeError, ValueError):
            raise TypeError("Ungültige Eingabe, n muss ein int sein")
        try:
            self.k = int(k)
        except (TypeError, ValueError):
            raise TypeError("Ungültige Eingabe, k muss ein int sein")
        if self.m < 1:
            raise ValueError("Ungültige Eingabe, die Anzahl der Zeilen muss mindestens 1 sein")
        if self.n < 1:
            raise ValueError("Ungültige Eingabe, die Anzahl der Spalten muss mindestens 1 sein")
        if self.k < 2:
            raise ValueError("Ungültige Eingabe, die Anzahl der aufeinanderfolgenden Steine, die für einen Sieg benötigt werden muss mindestens 2 sein")
        if self.k > max(self.m, self.n):
            raise ValueError("Ungültige Eingabe, k darf nicht größer als m und n sein")
        self.array = np.zeros((self.m,self.n), dtype= int)
    
    def place(self, row, col, player_number):
        if not 0 <= row <= self.m - 1:
            raise ValueError("Ungültige Eingabe, die angegebene Zeile liegt nicht auf dem Spielfeld")
        if not 0 <= col <= self.m - 1:
            raise ValueError("Ungültige Eingabe, die angegebene Spalte liegt nicht auf dem Spielfeld")
        if self.array[row][col] != 0:
            raise ValueError("Dieses Feld ist leider schon besetzt")
        if player_number == 1 or player_number == 2:
            self.array[row][col] = int(player_number)
        else:
            raise ValueError("Ungültige Eingabe, Die Nummer des Spielers kann nur 1 oder 2 sein.")