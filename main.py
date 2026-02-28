import random

# DO NOT change the logic of the game
# All you need to do is add a few lines of file handling code in 2 places

##################################################################################
# 1. Open the 'highscore.txt', read the file, 
# then create a variable high_score and assign to it the string of the file. 
#
# Write your code in this section:
  


##################################################################################

def game():

    print("=== Guess The Number Game ===")
    print("Current High Score (lowest attempts):", high_score)

    number = random.randint(1, 20)
    attempts = 0

    while True:
        guess = int(input("Guess a number between 1 and 20: "))
        attempts += 1

        if guess == number:
            print("Correct! You took", attempts, "attempts.")
            break
        elif guess < number:
            print("Too low!")
        else:
            print("Too high!")

    # Compare with high score
    if attempts < high_score:
        print("NEW HIGH SCORE!")

        ##################################################################################
        # 2. Open the 'highscore.txt' file here, and rewrite the file with the new highscore:
        
        ##################################################################################
    else:
        print("You did not beat the high score.")
        


if __name__ == "__main__":
    game()