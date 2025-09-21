#input() = A function that prompts the user to enter data and returns the entered data as a string 
Name = input("What is your name:")
age = input("How old are you?: ")

age = int(age) + 1

print(f"Hello {Name}")
print("Happy Birthday")
print(f"You are {age} years old ")
