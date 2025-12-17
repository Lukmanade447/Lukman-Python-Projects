#Asked chatgpt to create a code that; Set up the board size (8x8 chessboard), The Knight's possible moves in an "L" shape
N = 8
board = [[-1 for _ in range(N)] for _ in range(N)]  # -1 means unvisited

moves = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]


# Start the knight tour from top left corner
start_x, start_y = 0, 0

# Check if a move is valid - Asked chatgpt for code
def is_valid_move(x, y, board):
    return 0 <= x < len(board) and 0 <= y < len(board) and board[x][y] == -1

# Count the number of valid moves from a position
def count_valid_moves(x, y, board):
    count = 0
    for move in moves:
        new_x, new_y = x + move[0], y + move[1]
        if is_valid_move(new_x, new_y, board):
            count += 1
    return count

# Choose the move with the fewest onward moves
def choose_move(x, y, board):
    valid_moves = []
    for move in moves:
        new_x, new_y = x + move[0], y + move[1]
        if is_valid_move(new_x, new_y, board):
            valid_moves.append((new_x, new_y))

    # Sort moves by the number of valid moves they have (Warnsdorff's rule) - Asked Chatgpt
    valid_moves.sort(key=lambda move: count_valid_moves(move[0], move[1], board))
    return valid_moves[0] if valid_moves else None

# Display the board - Asked Chatgpt
def display_board(board):
    for row in board:
        print(" ".join(str(cell).rjust(2, ' ') for cell in row))
    print()

# Perform the knight's tour
def knight_tour():
    board[start_x][start_y] = 0  # Start from the top-left corner

    x, y = start_x, start_y
    move_count = 1

    # Continue moving the knight until all squares are visited - Asked Chatgpt
    while move_count < N * N:
        next_move = choose_move(x, y, board)
        if next_move is None:
            print("No more valid moves!")
            return False
        x, y = next_move
        board[x][y] = move_count
        move_count += 1
        display_board(board)

    print("Knight's tour completed!")
    return True

# Start the knight's tour
knight_tour()