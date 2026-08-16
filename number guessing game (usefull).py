import random
play_again = True
number = random.randint(0, 100)
guess = False
while play_again:
    while guess == False:
        guessed_number = int(input("Please enter your next guess from 1 to 100\n"))
        if guessed_number < number:
            print("Your number is too low ")
        elif guessed_number > number:
            print("Your guess is too high ")
        else:
            yes_no = int(input("You have guessed the number! You Win!! :D\nWould you like to play again? (1. Yes or 2. No) "))
            if yes_no == 1:
                guess = False
                play_again = True
            elif yes_no == 2:
                quit()