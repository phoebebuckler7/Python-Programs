# Getting the user to input a positive integer, and asking again when they don't, until they finally do
while True:
    try:
        n = int(input("Enter a positive integer: "))

        if n > 0:
            break
        else:
            print("Please enter a positive integer.")
            
    except ValueError:
            print("Please enter a positive integer.")

# Printing the squares of even numbers until the input
i = 0

while i**2 <= n:
    if i % 2 == 0:
        print(i**2)
    i = i + 1
