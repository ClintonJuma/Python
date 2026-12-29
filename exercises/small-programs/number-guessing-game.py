import random

secret_number = random.randint(1, 9)
guess = int(input("Guess a number between 1 and 9: "))

if guess == secret_number:
    print("Exactly right.")
elif guess > secret_number:
    print("Too high.")
else:
    print("Too low.")

print("The number was:", secret_number)
