# conditional experessions = teneray operator/ one line shortcut for if-else statements
# X if condition else Y


num = 5
a = 6
b = 7
age = 25
temp = 30
user_role = "admin"


result = "Even" if num % 2 == 0 else "Odd" 
max_num = a if a > b else b 
min_num = a if a < b else b 
status = "Adult" if age >= 18 else "Child"
weather = "Hot" if temp > 20 else "Cold"
access_level = "Full control" if user_role == "admin" else "Limited access"

print("Positive" if num > 0 else "Negative")
print(result)
print(max_num)
print(min_num)
print(status)
print(weather)
print(access_level)

