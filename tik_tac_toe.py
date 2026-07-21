#!/usr/bin/env python3
"""
Simple Tic-Tac-Toe game for two players.
Players take turns entering positions 1-9 corresponding to the board positions:
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
"""

def print_board(board):
    """Print the current state of the board."""
    for i in range(0, 9, 3):
        print(f"{board[i]} | {board[i+1]} | {board[i+2]}")
        if i < 6:
            print("-" * 9)


def check_winner(board, player):
    """Check if the given player has won."""
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def main():
    board = [str(i) for i in range(1, 10)]  # Initialize board with numbers 1-9
    current_player = "X"
    moves = 0

    print("Welcome to Tic-Tac-Toe!")
    print("Enter a number 1-9 to place your mark.")
    print_board(board)

    while moves < 9:
        try:
            move = int(input(f"Player {current_player}, enter your move (1-9): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if move < 1 or move > 9:
            print("Please enter a number between 1 and 9.")
            continue
        if board[move - 1] in ("X", "O"):
            print("That position is already taken. Try again.")
            continue

        # Update board
        board[move - 1] = current_player
        moves += 1
        print_board(board)

        if check_winner(board, current_player):
            print(f"Player {current_player} wins! Congratulations!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"
    else:
        print("It's a draw!")


if __name__ == "__main__":
    main()