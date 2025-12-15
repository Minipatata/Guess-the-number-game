#Write a Python Program to create a Guess the number game. 
# You can use different modules and functions to create this game. 
# Every time the user guesses wrong, drop a hint. 
# You can drop additional hints as well.
import random
num=random.randint(1,15)
running=True
while running:
    num_user=int(input("Please enter your guess that is between 1 and 15:"))
    if num_user==num:
        print("Good job! Your guess was correct")
        running=False
    else:
        print("sorry, your guess was incorrect. Let me give you a hint:")
        if num_user>num:
            print("Your number was too high")
        else:
            print("Your number was too low")