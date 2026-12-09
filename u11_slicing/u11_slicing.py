###SLICING

#strings,list >>> retrieve a subset of string or list
word = "SINGAPORE" # string -list of character
var1 = word[0]
print(var1)
var2 = word[0:4]
print(var2)


var3 = word[3:6]
print(var3)

var4 = word[5:9]
print(var4)

var5 = word[-1]
print(var5)

var6 = word[-4:] # -4 to theend
print(var6)

# skip letter
var7 =word[::2]
print(var7)

##REVERSE WORD -check PALIDROME
var8 = word[::-1]
print(var8)

#hannah, level, racecar
word = "SINGAPORE"
if word == word[::-1]:
    print(f"{word}is a palindrome")
else:
    print(f"{word} is not a palindrome")

#Check that you have a valid NRIC
#T1234567L
#S, T, F, G
#first char must be alphabet
#last char must be alpabet
#in the middle 7 digits
#total length is 9

#using while loop validate for proper NRIC
# .isalpha() to check for alphabet
#.isdigit() to check numbers
#len()
nric = "T1234567L"

# S1234567H - pass
# S12345674
# 11234567H
# S12567H
# SSSSSSSSH
# 123456789

while True:
    nric = input("Enter a NRIC").upper()

    if len(nric) != 9:
        print("NriC must be 9 characters long only.")
    elif not nric[0].isalpha():
        print("NRIC must start with an alphabet.")
    elif not nric[-1].isalpha():
        print("NRIC must end with an alphabet.")
    elif not nric[1:8].isdigit():
        print("The middle 7 characters must be digits.")
    else:
        print("Valid NRIC!")
        break


#refinement of program (10m) x 2 questions

#debugging of program (10m) x 1 questions

#development of program (25m) x 1 questions
