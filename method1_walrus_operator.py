# Method 1: Using Walrus operator (:=) inside the while loop
# This method asks for input directly in the loop condition



import random 
number = random.randint(1, 10)

attempts = 0

print("***Welcome to the Guessing Game!***")
print("I'm thinking of a number between 1 and 10.\n")

while (guess := int(input("Guess a number: "))) != number:
    attempts += 1 
    if guess > number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")
    print(f"Attempts so far: {attempts}\n")


attempts += 1  

print(f"Congratulations! You guessed the number {number} in {attempts} attempts!")