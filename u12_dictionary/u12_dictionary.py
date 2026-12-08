menu = {"spaghetti":15.95, "hamburger":7.90, "coke":4.50, "soup":5.70, "fries":6.00, "waffle":9.00}

# price_ham = menu["hamburger"]
# print(price_ham)
# #changing dictionary
# menu["spaghetti"] = 25.95
# print(menu)
# #add a key/value
# menu["pizza"] = 45.88
# print(menu)
# #delete key
# del menu["hamburger"]
# print(menu)

# #loop through a dictionary
# for food in menu:
#     # print(food)
#     print(f"{food} : ${menu[food]}")

# #check existence in dictionary
# choice = input("What do you want to eat?")
# if choice in menu:
#     print(f"{choice} cost ${menu[choice]}")
# else:
#     print(f"Sorry, we do not sell {choice}")



# Challenge 1: keep asking customer until customer say stop

# Challenge 2: keep a tally of what the customer order in total

# Challenge 3: show itemised receipt with total
order = {}
total = 0

print(menu)
while True:
    choice = input("What do you want to eat?")

    if choice == "stop":
        break
    if choice in menu:
        print(f"{choice} costs${menu[choice]}")
        order[choice] = menu[choice]
    # if choice in order: # means it exist in order
    #     order[choice] = order[choice] + 1
    # else:
    #     order[choice] = 1
        # total = total + menu[choice] # calculates the current total

    else:
        print(f"Sorry, we do not sell {choice}")

for food in order:
    price = order[food] ## price
    # price = menu[food]
    # subtotal = quantity * price
    total += price

    # print(f"{food} x {quantity} = ${subtotal}")
print(f"TOTAL: ${total}")
print("Thank you for your order")

   


    
