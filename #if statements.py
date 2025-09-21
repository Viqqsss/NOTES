#if statements (can be used with variables and make a condition or just use a boolean)
# else 

age = int(input("Enter your age: "))

# order matters since its line by line
if age >= 100:
    #note that under should be indented
    print("You are too old to sign up")
elif age >= 18:
    print("You are now signed up!")
elif age < 0:
    print("You haven't been born yet")
else: 
    print("You must be 18+ to sign up")

response = input("Would you like food? (Y/N)")

if response == "Y": #for comparisons use ==
    print("Have some food")
else:  
    print("No food for you")

name = input("Enter your name: ")

if name == " ":
    print("You did not type in your name!")
else:
    print(f"Hello {name}")

#Use of booleans with if statements
for_sale = True
#You could just use the boolean instead of a condiotn
#You can either write a condition or just use a boolean

if for_sale:
    print("This item is for sale")
else:
    print("This item is NOT for sale")

online = True

if online:
    print("The user is online")
else:
    print("The user is offline")
     