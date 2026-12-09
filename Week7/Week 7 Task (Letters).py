# importing modules
import random

# assigning the a list of letters (the alphabet) to a variable
letters = "abcdefghijklmnopqrstuvwxyz"

# getting the system to choose a random letter
input_letter = random.choice(letters)

# don't edit the code above
# put your code below here:

# outputting the chosen letter
print(input_letter)

# if-elif-else statement to determine what category the letter chosen falls under, creating an output variable to tell the user what category the letter is
if input_letter in "aeiou":
    output = "vowel"
elif input_letter == "y":
    output = "it depends"
else:
    output = "consonant"

# outputting whether the letter is a vowel, consonant, or 'it depends' meaning a 'y'
print(output)
