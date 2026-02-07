import random

print("Welcome to the Logic Guessing Game!")
print("I am thinking of a number between 1 and 100.")
print("Try to guess it!\n")

secret_number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    #  New Condition (Check Range)
    if guess > 100 or guess < 1:
        print(" Error: Please enter a number between 1 and 100.\n")
        continue   # Skip this round and ask again

    if guess < secret_number:
        print("Too Low! Try again.\n")

    elif guess > secret_number:
        print(" Too High! Try again.\n")

    else:
        print(" Congratulations! You guessed it right!")
        print(" Number:", secret_number)
        print(" Attempts:", attempts)

        break
