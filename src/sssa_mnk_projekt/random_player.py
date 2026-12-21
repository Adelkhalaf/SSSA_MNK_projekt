import random 

class Random_Player(Player):
    def __init__(self, name, number):
        super().__init__(name,number)

    def choose_move(self, board):
        freie_felder = []      #leere Liste wird für freie Felder erstellt

        for row in range(board.m):   #Geht alle Zeilen durch
            for col in range(board.n):   #Geht alle Spalten durch
                if board.array[row][col]==0:   #Ist das Feld frei
                    freie_felder.append(row, col) #Die Koordinaten werden in der liste gespeichert
        if len(freie_felder)==0:      #Ist die liste leer
            return None

        return random.choice(freie_felder)            