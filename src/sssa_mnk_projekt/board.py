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
        self.array = np.zeros((self.m,self.n), dtype= int)
        #muss noch fehlermeldung erstellen wenn m oder n 0 oder kleiner sind
    
    def place(self, row, col, player_number):
        if 1 <= player_number <= 2:
            self.array[row][col] = player_number
        #prüfung und fehlermeldung mit try except raise usw. kommt noch