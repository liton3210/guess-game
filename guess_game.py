


import random

def get_valid_number(prompt: str, low: int, high: int) -> int:
    """ Get valid number from the user."""
    while True:
        user = input(prompt)
        if not user.isdigit():
            print("\nPlease enter a valid number.")
            continue

        number = int(user)
        if number < low or number > high:
            print(f"\nPlease enter a number between {low} and {high}")
            continue

        return number


def guess_game() -> None:
    """ Continue the game until win."""
    target = random.randint(1, 6)
    while True:
        guess = get_valid_number("\nGuess the number: ", 1, 6)

        if guess > target:
            print("too high! try again.")
        elif guess < target:
            print("too low! try again.")
        else:
            print("Congrat's you win!🎉")
            break
        
def play_again() -> bool:
    """ Ask to user for play again."""
    answer = input("\nDo you want to play again (yes/no)? ")
    if answer in ("yes", "y"):
        return True
    if answer in ("no", "n"):
        return False
    print("\nPlease enter a right word.")


def main() -> None:
    while True:
        guess_game()
        if not play_again():
            print("\nThanks for playing")
            break


if __name__ == "__main__":
    main()