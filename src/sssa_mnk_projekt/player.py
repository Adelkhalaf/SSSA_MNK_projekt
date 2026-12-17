import re
class Player:
    def __init__(self, name, number):
        self.name: str = name
        self.player_number: int = number

    def choose_move(self, board):
        spalten = {
            "a": 0, "b": 1, 
            "c": 2, "d": 3, 
            "e": 4, "f": 5, 
            "g": 6, "h": 7, 
            "i": 8, "j": 9
        } # 0 indexerung array spalten
        zeilen = {
            "1": 0, "2": 1, 
            "3": 2, "4": 3, 
            "5": 4, "6": 5, 
            "7": 6, "8": 7, 
            "9": 8, "10": 9
        } # 0 indexerung array zeilen
        trennen_row_col_save = { "zahl": "", "buchstaben": "" } # hier werden die getrene infos gespichert über spalten und zeilen
        eingabe = board.strip().lower()
        if not eingabe: #wenn is eine leere eingabe ist 
            return "nicht gültige eingabe, die eingabe nochmal richtig eingeben"
        trennen_spalte_zeile = re.split(r'(\d+)', eingabe) # hier wird die eingabe getrent also 10 von buchstaben trenen mit regex
        if "" in trennen_spalte_zeile:
            trennen_spalte_zeile.remove("") # leer zeichen entfernen 
        for i in trennen_spalte_zeile:# in kleinbuchstaben umwandeln und aufteilen, danach in zeilen und spalten umwandeln
            if i.isdigit():
                trennen_row_col_save["zahl"] = str(i)
            else:
                trennen_row_col_save["buchstaben"] = str(i)
        try:
            spalten_nullbasiert = spalten[trennen_row_col_save["buchstaben"]]
            zeilen_nullbasiert = zeilen[trennen_row_col_save["zahl"]]
            return zeilen_nullbasiert, spalten_nullbasiert # ruckgabe der zeilen und spalten in 0 indexerung -> (zeilen,spalten)
        except KeyError:
            return "die eingabe liegt in der spielfeld bzw die eingabe existiert nciht"

a = Player("a",1)

b = print(a.choose_move("11a"))