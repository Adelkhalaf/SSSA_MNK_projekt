class Player:
    def __init__(self, name, number):
        self.name: str = name
        self.player_number: int = number

    def choose_move(self, board):
        #split_board = board.strip().split()
        a =()
        for i in board:
            a = a + (i,)
        return print(a)
    
a = Player("John", 1)
a.choose_move("3b")
