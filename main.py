import random
comp_guese=random.randint(1,10)
playing=True
while playing:
    user_guess=int(input("Enter a number between 1 to 10:"))
    if user_guess==comp_guese:
        print("you win you have guesed  the correct number")
        playing=False
    else:
        print("you lose try again")