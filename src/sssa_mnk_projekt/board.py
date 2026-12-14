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
        if not 0 <= col <= self.n - 1:
            raise ValueError("Ungültige Eingabe, die angegebene Spalte liegt nicht auf dem Spielfeld")
        if self.array[row][col] != 0:
            raise ValueError("Dieses Feld ist leider schon besetzt")
        if player_number == 1 or player_number == 2:
            self.array[row][col] = int(player_number)
        else:
            raise ValueError("Ungültige Eingabe, Die Nummer des Spielers kann nur 1 oder 2 sein.")
        
    def display(self):
        buchstaben_zuweisung = "abcdefghij"[:self.n]
        print("   " + " ".join(buchstaben_zuweisung))
        wert_zu_zeichen = {0:".", 1:"X", 2:"O"}
        for zeile_index in range(self.m):
            zeile = self.array[zeile_index]
            zeichen = []
            for wert in zeile:
                zeichen.append(wert_zu_zeichen[wert])
            print(str(zeile_index + 1).rjust(2) + " " + " ".join(zeichen))
    
    def winner(self):
        #waagerecht
        for zeile in self.array:
            zaehler_spieler1 = 0
            zaehler_spieler2 = 0
            for wert in zeile:
                if wert == 0:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = 0
                elif wert == 1:
                    zaehler_spieler1 = zaehler_spieler1 + 1
                    zaehler_spieler2 = 0
                elif wert == 2:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = zaehler_spieler2 + 1
                if zaehler_spieler1 == self.k:
                    return 1
                elif zaehler_spieler2 == self.k:
                    return 2
         #senkrecht       
        for spalte in range(self.n):
            zaehler_spieler1 = 0
            zaehler_spieler2 = 0
            for zeile_index in range(self.m):
                wert = self.array[zeile_index][spalte]
                if wert == 0:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = 0
                elif wert == 1:
                    zaehler_spieler1 = zaehler_spieler1 + 1
                    zaehler_spieler2 = 0
                elif wert == 2:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = zaehler_spieler2 + 1
                if zaehler_spieler1 == self.k:
                    return 1
                elif zaehler_spieler2 == self.k:
                    return 2
        
        #diagonal oben nach unten
        start_felder = []
        for spalte in range(self.n):
            start_felder.append((0,spalte))
        for zeile in range(1, self.m):
            start_felder.append((zeile, 0))
        for start_zeile, start_spalte in start_felder:
            zaehler_spieler1 = 0
            zaehler_spieler2 = 0
            zeile = start_zeile
            spalte = start_spalte
            while zeile < self.m and spalte < self.n:
                wert = self.array[zeile][spalte]
                if wert == 0:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = 0
                elif wert == 1:
                    zaehler_spieler1 = zaehler_spieler1 + 1
                    zaehler_spieler2 = 0
                elif wert == 2:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = zaehler_spieler2 + 1
                if zaehler_spieler1 == self.k:
                    return 1
                elif zaehler_spieler2 == self.k:
                    return 2
                zeile = zeile + 1
                spalte = spalte + 1
    #diagonal unten nach oben
        start_felder = []
        for zeile in range(self.m):
            start_felder.append((zeile, 0))
        for spalte in range(1, self.n):
            start_felder.append((self.m - 1, spalte))
        for start_zeile, start_spalte in start_felder:
            zaehler_spieler1 = 0
            zaehler_spieler2 = 0
            zeile = start_zeile
            spalte = start_spalte
            while zeile >= 0 and spalte < self.n:
                wert = self.array[zeile][spalte]
                if wert == 0:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = 0
                elif wert == 1:
                    zaehler_spieler1 = zaehler_spieler1 + 1
                    zaehler_spieler2 = 0
                elif wert == 2:
                    zaehler_spieler1 = 0
                    zaehler_spieler2 = zaehler_spieler2 + 1
                if zaehler_spieler1 == self.k:
                    return 1
                elif zaehler_spieler2 == self.k:
                    return 2
                zeile = zeile - 1
                spalte = spalte + 1
        return None