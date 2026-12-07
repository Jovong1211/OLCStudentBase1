import random
num = random.randint(1, 100)
print(num)

for i in range(7):
    while True:
        guess = int(input("What is your guess? "))
        if guess < 1 or guess > 100:
            print("Guess must be between 1 to 100")
        else:
            print("Valid guess")
            break    

        ## check whether guess is < 1 or more than 100 , print

    if guess == num:
        print("Correct!!!!")
        break
    elif guess < num:
        print("Higher")
    else:
        print("Smaller")
else:
    print("Ran out of guesses, Game over!")
    print(f"The corrct number was{num}")   
        