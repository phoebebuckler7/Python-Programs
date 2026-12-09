# Question 3


# importing module
import random

# selecting a random number from 1-100
number = random.randint(1, 100)

# setting the won variable to false to begin with, only changes if they win
won = False

# creates a loop so that the user has 5 guesses
for i in range(5):
    guess = int(input("Guess the number (1-100): ")) # creates the guess variable where users input what they think the number is
    if guess == number:
        print("You win!")
        won = True # changes the won variable to true as the user has won, and does not need to be shown the final line of code
        break # ends the loop as the user has won so doesn't need to guess again
    elif guess > number:
        print("Too high.")
    else:
        print("Too low.")

# the won variable should remain as false if the user did not guess the correct answer, so this ends the loop telling them what the actual number was
if won == False:
    print(f"You lose! The number was {number}")
    
        
