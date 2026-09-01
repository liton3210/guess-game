



import random


"""  Use a function to organize the projectt"""
def guess_game():

    """ Show the game again after winning """
    while True:
        number = random.randint(0, 6)
        print("\n" + "welcome to the Guess Game!".center(50))
        print("~" * 50)
        print("Take a number between (0, 6) ")

        """ make the game loop forever """
        while True:
            try: 
                user = int(input("Enter a number: "))
                
                if not 0 <= user <= 6:
                    print("please Enter a number between (0, 6)")
                    continue

                if user > number :
                    print("The number is too high!! try again")

                elif user < number:
                    print("The number is too low! try again")

                else:
                    print("Congrat's, you win!🎉 ")
                    break
            except ValueError:
                print("Enter a valid number")


        """ Keep asking until the user guesses correctly  """
        play_again = input("Do you want to play again (yes/no)? ")
        if play_again.lower() in("yes", "y"): # if play_again == "yes: (continue)
            continue
        else:
            break

# def test_guess_game():
#     assert guess_game()


if __name__ == "__main__":
    guess_game()