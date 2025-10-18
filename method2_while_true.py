# Method 2: Using while True with break
# This method counts every attempt, including the correct guess

import random
number = random.randint(1, 10)

attempts = 0

print("***Welcome to the Guessing Game!***")
print("I'm thinking of a number between 1 and 10.\n")

while True:
  guess = int(input("Guess a number: "))
  attempts += 1
  if guess == number:
    break
  elif guess > number:
    print("Too high! Guess again.")
  else:
    print("Too low! Guess again.")
  print(f"\n< Attempts so far: {attempts} >\n")
print(f"congratulations! You guessed the number {number} in {attempts} attempts!")
