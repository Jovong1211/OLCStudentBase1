#function - group codes together into 1 block



# def hello():
#     print("How are you?")


# def greeting(yourname):
#     print(f"Hello, {yourname}")

#     hello()

#     print(f"My name is {myname}")

# greeting("Jovan", "David")

# greeting("Jovan")
# greeting("Zhi Ning")
# greeting("Rafael")

def area_square(length):

    area =length * length

    return area

#find the total area of 5 square , 5, 7, 9, 11, 13

a1 =(area_square(5))
a2 =(area_square(7))
a3 = (area_square(9))
a4 = (area_square(11))
a5 = (area_square(13))

print(a1+a2+a3+a4+a5)

# int()
# max()
# min()

#find the total area of the squares of these number
nums = [23,54,36,756,623,43,75,659,645,47,87]

total = 0

for num in nums:
    total += area_square(num)
print(f"Total area: ", {total})