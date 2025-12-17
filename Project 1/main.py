class CheckersGame:
    def __init__(self, board):
        # Initialize the board and validate it
        if self.is_valid_board(board):
            self.board = board
        else:
            raise ValueError("Invalid checkerboard.")

    #code source from Chatgpt
    def is_valid_board(self, board):
        # Ensure the board is 8x8 and contains only valid characters: 'B', 'W', or ' '.
        if len(board) != 8 or any(len(row) != 8 for row in board):
            return False
        for row in board:
            if any(cell not in ('B', 'W', ' ') for cell in row):
                return False
        return True

    def get_max_jumps(self):
        max_jumps = 0






#Create an object (instance) of the CheckersGame
board = [
    ['B', ' ', 'B', ' ', 'B', ' ', 'B', ' '],
    [' ', 'B', ' ', 'B', ' ', 'B', ' ', 'B'],
    ['B', ' ', 'B', ' ', 'B', ' ', 'B', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    ['W', ' ', 'W', ' ', 'W', ' ', 'W', ' '],
    [' ', 'W', ' ', 'W', ' ', 'W', ' ', 'W'],
    ['W', ' ', 'W', ' ', 'W', ' ', 'W', ' ']
]




