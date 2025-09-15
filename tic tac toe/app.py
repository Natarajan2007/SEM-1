import random
import time
import sys

# --- Helper: slow typing effect ---
def slow_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# --- Display the board ---
def print_board(board):
    slow_print("")  # blank line
    for i in range(3):
        slow_print(" | ".join(board[i]))
        if i < 2:
            slow_print("---------")
    slow_print("")

# --- Check for winner ---
def check_winner(board, player):
    win_cond = [
        [(0,0),(0,1),(0,2)],  # rows
        [(1,0),(1,1),(1,2)],
        [(2,0),(2,1),(2,2)],
        [(0,0),(1,0),(2,0)],  # cols
        [(0,1),(1,1),(2,1)],
        [(0,2),(1,2),(2,2)],
        [(0,0),(1,1),(2,2)],  # diagonals
        [(0,2),(1,1),(2,0)]
    ]
    return any(all(board[x][y] == player for x, y in line) for line in win_cond)

# --- Check if board full ---
def is_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))

# --- AI finds the best move ---
def best_move(board):
    # 1. Win if possible
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                if check_winner(board, "O"):
                    return i, j
                board[i][j] = " "

    # 2. Block player
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                if check_winner(board, "X"):
                    board[i][j] = " "
                    return i, j
                board[i][j] = " "

    # 3. Take center
    if board[1][1] == " ":
        return 1, 1

    # 4. Take corner
    for i, j in [(0,0),(0,2),(2,0),(2,2)]:
        if board[i][j] == " ":
            return i, j

    # 5. Take any side
    for i, j in [(0,1),(1,0),(1,2),(2,1)]:
        if board[i][j] == " ":
            return i, j

# --- Main game loop ---
def play():
    board = [[" " for _ in range(3)] for _ in range(3)]
    slow_print("Welcome to Tic Tac Toe!")
    slow_print("You are X, Computer is O.")
    slow_print("Enter numbers 1-9 to play like this:")
    slow_print("1 | 2 | 3")
    slow_print("---------")
    slow_print("4 | 5 | 6")
    slow_print("---------")
    slow_print("7 | 8 | 9")
    print_board(board)

    while True:
        # Player move
        while True:
            try:
                move = int(input("Your move (1-9): ")) - 1
                row, col = divmod(move, 3)
                if board[row][col] == " ":
                    board[row][col] = "X"
                    break
                else:
                    slow_print("That spot is already taken. Try again.")
            except (ValueError, IndexError):
                slow_print("Invalid input. Please enter a number between 1 and 9.")

        print_board(board)

        if check_winner(board, "X"):
            slow_print("🎉 You win!")
            break
        if is_full(board):
            slow_print("It's a draw!")
            break

        # Computer move
        slow_print("Computer is thinking", delay=0.1)
        for _ in range(3):  # "typing dots"
            sys.stdout.write(".")
            sys.stdout.flush()
            time.sleep(0.4)
        print()

        row, col = best_move(board)
        board[row][col] = "O"
        print_board(board)

        if check_winner(board, "O"):
            slow_print("💻 Computer wins!")
            break
        if is_full(board):
            slow_print("It's a draw!")
            break

# --- Game entry point ---
def main():
    while True:
        play()
        choice = input("Play again? (y/n): ").strip().lower()
        if choice != "y":
            slow_print("Thanks for playing! Goodbye 👋")
            break

if __name__ == "__main__":
    main()
