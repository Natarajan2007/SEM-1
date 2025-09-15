import random
import sys
import time

def slow_print(text, delay=0.03):
    """Print text character by character like a human typing."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def play():
    slow_print("Welcome to the Number Guessing Game!")
    slow_print("I am thinking of a number between 1 and 100...")
    number = random.randint(1, 100)
    attempts = 0

    while True:
        attempts += 1
        guess = input("Your guess: ")
        if not guess.isdigit():
            slow_print("Hmm... that's not a valid number. Try again.")
            continue

        guess = int(guess)
        if guess < number:
            slow_print("Too low! Try a bigger number.")
        elif guess > number:
            slow_print("Too high! Try a smaller number.")
        else:
            slow_print(f"🎉 Correct! You guessed it in {attempts} attempts!")
            break

    play_again = input("Play again? (y/n): ").lower()
    if play_again == "y":
        play()
    else:
        slow_print("Thanks for playing! Goodbye 👋")

if __name__ == "__main__":
    play()
