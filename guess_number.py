import random

''' This mini project is to learn basic logic and commands using Python'''

print("Welcome to the Guess Number Game\n You have 5 chances to guess the number. Let's start!")

low = int(input("Enter the lower bound: "))
high = int(input("Enter the high bound: "))

print(f"\nUse your 5 changes to guess an integer number between {low} and {high}. Good luck!")

num = random.randint(low, high)
chances = 5
attemp = 0

while attemp < chances:
    attemp += 1
    guess = int(input("Enter with your guess number: "))

    if guess == num:
        print(f"You got it right in {attemp} attempts! Well done!")
        break

    elif attemp >= chances and guess != num:
        print(f"Oh boy :/ not this time. You've tried {attemp} times. The lucky number was {num}")
    
    elif guess < num:
        print("Oops too low. Try a higher number.")

    elif guess > num:
        print("Oops too high. Try a lower number.")

