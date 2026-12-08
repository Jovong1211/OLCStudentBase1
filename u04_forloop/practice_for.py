###########################################################
# Part 3. IN-CLASS Practice Exercises For loops
#
# Focus: Python for-loops (range, strings, lists, dicts, indexes)
###########################################################


#------------------------------------------------------------
# Exercise 1: Count Up with range(stop)
# Print the numbers 0 to 9 
# Use: range(10)
# Bonus Challenge: Print on one line, separated by spaces.

# Example: Output = 0 1 2 3 4 5 6 7 8 9

for i in range(10):
    print(i)





#------------------------------------------------------------
# Exercise 2: Count Down with range(start, stop, step)
# Print 10 down to 1 
# Bonus Challenge: Print on one line, separated by spaces.
# Example: Output = 10 9 8 7 6 5 4 3 2 1

for i in range(10, 0, -1):
    print(i)





#------------------------------------------------------------
# Exercise 3: Evens in a Range
# Print all even numbers from 2 to 20.
# Bonus Challenge: Print on one line, separated by spaces.
# Example: Output = 2 4 6 8 10 12 14 16 18 20

for i in range(2, 21, 2):
    print(i)





#------------------------------------------------------------
# Exercise 4: Multiples with Steps
# Print the first 6 multiples of 9.
# Use: range(start, stop, step) where step = 9
# Tip: Think about where to stop so you get 6 numbers.
# Example: Output = 9 18 27 36 45 54

for i in range(9, 55, 9):
    print(i)





#------------------------------------------------------------
# Exercise 5: Running Total (Accumulator)
# Compute the sum of all integers from 1 to 100 (inclusive) and print it.
# Use: range(1, 101)
# Example: Output = 5050

total = 0

for i in range(1, 101):
    total = total + i
print(total)





#------------------------------------------------------------
# Exercise 6: Sum of Multiples
# Compute the sum of multiples of 3 from 3 to 30 (inclusive).
# Use: range(3, 31, 3)
# Example: Output = 165
total = 0
for i in range(3, 31, 3):
    total = total + i
    print(i)





#------------------------------------------------------------
# Exercise 7: Loop Through a String (characters)
# Count the vowels in the string and print the total.
# Data:
# text = "Computhink Academy"
# Vowels: a, e, i, o, u (case-insensitive)
# Example: Output = 7

text = "computhink academy"
vowels = "aeiou"
count = 0
for char in text:
    if char in vowels:
        count = count + 1
print(count)





#------------------------------------------------------------
# Exercise 8: Loop Through a String Using Index
# Print each character with its index in the format: index:char
# Data:
# name = "Python"
# Example: 
# 0:P
# 1:y
# 2:t
# 3:h
# 4:o
# 5:n

country = "CHINA"
for i in range(len(country) ):
    print(f"{i} : {country[i]}")

