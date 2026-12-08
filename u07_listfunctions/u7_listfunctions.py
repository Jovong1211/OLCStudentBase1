planets = ["mercury", "venus", "earth", "mars", "jupiter", "saturn", "neptune", "uranus"]

var1 = planets[5]
print(var1)

planets[3] = "musk"
print(planets)

del planets[4]
print(planets)

planets.remove("saturn")
print(planets)

planets.append("pluto")
print(planets)

for p in planets:
    print(p)


check = "earth"
if check in planets:
    print(f"{check} is a planet")
else:
    print(f"{check} is not a planet")


country = "SINGAPORE"#list of char
print(country[0])




#------------------------------------------------------------
# Exercise 13: Loop through a List (index + value)
# Print each item with a 1-based index like "1) apple", "2) banana", ...
# Data:
fruits = ["apple", "banana", "cherry", "durian"]

for i in range(1,len(fruits)):
    print(f"{i} : {fruits[i]}")
    





