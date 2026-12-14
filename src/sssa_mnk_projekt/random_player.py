import random 

class Random_Player(Player):

#superinit
    def choose_move(self, board):
        spalten = {"a":0, "b":1, "c":2, "d":3, "e":4, "f":5, "g":6, "h":7, "i":8, "j":9}    
        zeilen = {"1":0, "2":1, "3":2, "4":3, "5":4, "6":5, "7":6, "8":7, "9":8, "10":9}

    zufaellige_spalte = random.choice(list(spalten.values()))
    zufaellige_zeile = random.choice(list(zeilen.values())) 

    return zufaellige_spalte, zufaellige_zeile



