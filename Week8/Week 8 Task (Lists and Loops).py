# importing module
from random import *

# Assigning a list of the Friday Night Dinner characters to a variable
characters = ["Jackie", "Martin", "Adam", "Jonny", "Jim", "Wilson"]

# rearranging the order of the list of characters randomly
shuffle(characters)

# formatting the list
# using a for loop to ensure all of the character names are used
for i in range(len(characters)):
    if i == len(characters) - 1: # determines whether it is the final character's name
        print(f"{characters[i]}.") # prints the final character's name with a full stop after
    elif i == len(characters) - 2: # determines whether it is the penultimate character's name
        print(f"{characters[i]} and", end=" ") # prints the penultimate character's name with 'and' and a comma after, end=" " makes sure all names are printed on the same line
    else:
        print(f"{characters[i]},", end=" ") # prints all of the character names other than the final and penultimate one with a comma after
