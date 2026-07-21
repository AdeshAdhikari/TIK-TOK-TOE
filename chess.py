# chess.py
# Simple text-based chess game for two players.

def init_board():
    """Initialize the chess board with starting position."""
    board = [
        ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
        ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.', '.', '.'],
        ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
        ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
    ]
    return board

def print_board(board):
    """Print the board with coordinates."""
    print("  a b c d e f g h")
    for i, row in enumerate(board):
        rank = 8 - i
        print(f"{rank} {' '.join(row)} {rank}")
    print("  a b c d e f g h\n")

def algebraic_to_index(pos):
    """Convert algebraic notation (e.g., 'e2') to (row, col) indices."""
    if len(pos) != 2:
        return None
    file = pos[0].lower()
    rank = pos[1]
    if file < 'a' or file > 'h' or rank < '1' or rank > '8':
        return None
    col = ord(file) - ord('a')
    row = 8 - int(rank)
    return row, col

def index_to_algebraic(row, col):
    """Convert (row, col) indices to algebraic notation."""
    file = chr(ord('a') + col)
    rank = str(8 - row)
    return f"{file}{rank}"

def piece_at(board, pos):
    """Return piece at given algebraic position, or None if off-board."""
    idx = algebraic_to_index(pos)
    if idx is None:
        return None
    r, c = idx
    return board[r][c]

def is_white_piece(piece):
    return piece.isupper()

def is_black_piece(piece):
    return piece.islower()

def get_piece_type(piece):
    return piece.lower()

def in_bounds(row, col):
    return 0 <= row < 8 and 0 <= col < 8

def is_path_clear(board, start, end, step_row, step_col):
    """Check if squares between start (exclusive) and end (exclusive) are empty."""
    r, c = start
    er, ec = end
    r += step_row
    c += step_col
    while (r, c) != (er, ec):
        if board[r][c] != '.':
            return False
        r += step_row
        c += step_col
    return True

def is_valid_move(board, piece, start, end):
    """Check if the move is valid for the piece (simplified rules)."""
    if piece == '.':
        return False
    s_idx = algebraic_to_index(start)
    e_idx = algebraic_to_index(end)
    if s_idx is None or e_idx is None:
        return False
    sr, sc = s_idx
    er, ec = e_idx
    if not (in_bounds(sr, sc) and in_bounds(er, ec)):
        return False
    # Cannot move onto own piece
    target = board[er][ec]
    if (is_white_piece(piece) and is_white_piece(target)) or \
       (is_black_piece(piece) and is_black_piece(target)):
        return False

    dx = ec - sc
    dy = er - sr  # note: row increases downward
    abs_dx = abs(dx)
    abs_dy = abs(dy)

    ptype = get_piece_type(piece)
    # Pawn
    if ptype == 'p':
        direction = -1 if is_white_piece(piece) else 1  # white moves up (row-1), black down
        start_row = 6 if is_white_piece(piece) else 1
        # move forward
        if dx == 0 and dy == direction and board[er][ec] == '.':
            return True
        # double move from start
        if dx == 0 and dy == 2 * direction and sr == start_row and board[sr + direction][sc] == '.' and board[er][ec] == '.':
            return True
        # capture
        if abs_dx == 1 and dy == direction and board[er][ec] != '.':
            return True
        return False
    # Rook
    if ptype == 'r':
        if dx == 0 or dy == 0:
            step_row = 0 if dx == 0 else (1 if dy > 0 else -1)
            step_col = 0 if dy == 0 else (1 if dx > 0 else -1)
            return is_path_clear(board, (sr, sc), (er, ec), step_row, step_col)
        return False
    # Knight
    if ptype == 'n':
        return (abs_dx == 1 and abs_dy == 2) or (abs_dx == 2 and abs_dy == 1)
    # Bishop
    if ptype == 'b':
        if abs_dx == abs_dy:
            step_row = 1 if dy > 0 else -1
            step_col = 1 if dx > 0 else -1
            return is_path_clear(board, (sr, sc), (er, ec), step_row, step_col)
        return False
    # Queen
    if ptype == 'q':
        if dx == 0 or dy == 0 or abs_dx == abs_dy:
            step_row = 0 if dx == 0 else (1 if dy > 0 else -1)
            step_col = 0 if dy == 0 else (1 if dx > 0 else -1)
            return is_path_clear(board, (sr, sc), (er, ec), step_row, step_col)
        return False
    # King
    if ptype == 'k':
        return max(abs_dx, abs_dy) == 1
    return False

def make_move(board, start, end):
    """Move piece from start to end, assuming move is valid."""
    s_idx = algebraic_to_index(start)
    e_idx = algebraic_to_index(end)
    sr, sc = s_idx
    er, ec = e_idx
    board[er][ec] = board[sr][sc]
    board[sr][sc] = '.'

def main():
    board = init_board()
    current_player = 'white'  # white starts
    print("Welcome to Simple Chess!")
    print("Enter moves in algebraic notation, e.g., 'e2 e4'")
    print("Type 'quit' to exit.\n")
    while True:
        print_board(board)
        if current_player == 'white':
            print("White to move")
        else:
            print("Black to move")
        move_input = input("Your move: ").strip()
        if move_input.lower() == 'quit':
            print("Goodbye!")
            break
        parts = move_input.split()
        if len(parts) != 2:
            print("Invalid input. Please enter two positions separated by space.")
            continue
        start, end = parts
        piece = piece_at(board, start)
        if piece is None:
            print("Invalid position.")
            continue
        # Check turn
        if current_player == 'white' and not is_white_piece(piece):
            print("That is not your piece.")
            continue
        if current_player == 'black' and not is_black_piece(piece):
            print("That is not your piece.")
            continue
        if not is_valid_move(board, piece, start, end):
            print("Invalid move for that piece.")
            continue
        make_move(board, start, end)
        # Switch player
        current_player = 'black' if current_player == 'white' else 'white'
    # Optional: final board
    print_board(board)

if __name__ == "__main__":
    main()