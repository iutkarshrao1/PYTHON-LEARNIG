
board = [" " for i in range(9)]

def display_board():
    print()
    for i in range(3):
        print(" " + " | ".join(board[i*3:i*3+3]))
        if i < 2:
            print("---+---+---")

def check_winner():
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] != " ":
            return True

    return False

player = "X"
moves = 0

print("===== TIC TAC TOE =====")
print("Choose positions from 1 to 9.")

while moves < 9:
    display_board()

    try:
        position = int(input(f"Player {player}, choose position: "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if position < 1 or position > 9:
        print("Choose between 1 and 9!")
        continue

    if board[position - 1] != " ":
        print("Position already occupied!")
        continue

    board[position - 1] = player
    moves += 1

    if check_winner():
        display_board()
        print("Player", player, "wins!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"

if moves == 9 and not check_winner():
    display_board()
    print("Match Draw!")
