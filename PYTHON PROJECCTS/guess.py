# we have to guess the number from th ecomputer 
import random
def guess(x):
    random_num=random.randint(1,x)
    guess=0
    while guess!=random_num:
        guess=int(input(f"guess the number between 1 to {x}"))
        if(guess>random_num):
            print("your number is greater than the given number")
        elif guess<random_num:
            print("your number is less than the given number")
    print(f"yah! you guessed the correct number :{random_num}")
x=int(input("enter the range of the number"))
guess(x)
        