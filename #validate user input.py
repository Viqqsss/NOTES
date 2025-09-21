#validate user input
# 1. username is no more than 12 chars
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter a username:")
spaces = username.find(" ")
digits = username.isalpha()

if len(username) > 12:
    print("Your username cant be more than 12 characters")
elif not spaces == -1: 
    print("Your username can't contain spaces")
elif not digits == True:
    print("Your username can't have numbers")

else:
    print(f"Welcome {username}")