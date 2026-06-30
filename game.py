import random

l = ["Snake", "Water", "Gun"]


run = True

while run:
    user = input("Enter your choice : ").lower()
    comp = random.choice(l).lower()
    print(f"Your Choice was {user}.\ncomputer`s choice was {comp}.")
    if user=="snake" and comp=="water":
        print("You Win!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user=="water" and comp=="snake":
        print("You Lose!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user=="water" and comp=="gun":
        print("You Win!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user=="gun" and comp=="water":
        print("You Lose!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user=="gun" and comp=="snake":
        print("You Win!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user=="snake" and comp=="gun":
        print("You Lose!")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    elif user==comp:
        print("Its A Tie")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    else:
        print("Something went wrong")
        yon = input("Do u want to continue the game (Y/N) : ").lower()
    
    if yon=="n":
        run=False
        print("Thank You For playing")
    else:
        print("Here You GO!")








