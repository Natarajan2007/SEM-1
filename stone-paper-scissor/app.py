import random

def play_game():
    print("Welcome to Stone-Paper-Scissors!")
    print("Enter R for Stone, P for Paper, S for Scissors\n")
    
    choices = {"R": "Stone", "P": "Paper", "S": "Scissors"}
    score_player = 0
    score_computer = 0

    while True:
        player_choice = input("Enter your choice (R/P/S): ").upper()
        if player_choice not in choices:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(list(choices.keys()))
        print(f"Computer chose: {choices[computer_choice]}")

        # Determine winner
        if player_choice == computer_choice:
            print("It's a tie!")
        elif (player_choice == "R" and computer_choice == "S") or \
             (player_choice == "S" and computer_choice == "P") or \
             (player_choice == "P" and computer_choice == "R"):
            print("You win this round!")
            score_player += 1
        else:
            print("Computer wins this round!")
            score_computer += 1

        print(f"Score => You: {score_player} | Computer: {score_computer}")

        # Play again?
        again = input("Play again? (Y/N): ").upper()
        if again != "Y":
            print("Thanks for playing!")
            break

# Start the game
play_game()
