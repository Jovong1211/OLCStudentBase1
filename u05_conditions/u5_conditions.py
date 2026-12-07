num1 = 100
num2 = 20

# if num1 > num2:
#     print("num1 is bigger")
# elif num1 == num2:
#     print("num1 equal num2") 
# else:
#     print("num1 is not bigger") 

# password = "password"

# userpw = input("Enter a password: ")

# if password == userpw:
#     print("Access grated")
# else:
#     print("Access denied")

#how to generate a random number 

import random

score = 0

num_questions = int(input("How many questions do you want? "))

for i in range(num_questions):
    rannum1 = random.randint(10, 100)
    rannum2 = random.randint(10, 100)

    answer = int(input(f"what is {rannum1} + {rannum2}?"))
    if answer == rannum1 + rannum2:
        print("Correct!")
        score += 1
    else:
        print("Wrong")
print(f"You got {score} out of {num_questions}")
##Challenge 1 : ask 3 questions
##Challenge 2 : calculate score 
