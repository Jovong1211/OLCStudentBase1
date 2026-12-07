#for while >>>>

#while loop validation?input validation

count = 0
# while count < 10:
#     print(count)
#     count = count + 1

#input validation 

while True:  # infinite loop
    age = input("Enter your age: ")

    if not age.isdigit():
        print("You must enter a number.")
    elif int(age) <1 or int(age) > 100:
        print("Age must be between 1 to 100.")
    else:
        print("age accepted")
        break                
    