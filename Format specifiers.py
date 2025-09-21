# format specifiers =  {value:flags} format a vlue based on what flags are inserted

price1 = 3.14159
price2 = -987.65
price3 = 1202.34

print(f"Price 1 is ${price1:.2f}") # 2 decimal points, f is float
print(f"Price 2 is ${price2:.2f}")
print(f"Price 3 is ${price3:.2f}")

print(f"Price 1 is ${price1:10}") #Adds 10 spaces to a number - pads
print(f"Price 2 is ${price2:010}") # 0 padded meaning zeroes are added beforehand
print(f"Price 3 is ${price3:<10}") # < left justify
                                # > right justify
                                # ^ center
print(f"Price 1 is ${price1:+}") #preceeded with a positive number
print(f"Price 2 is ${price2: }") #makes everything equally formatted
print(f"Price 3 is ${price3:,}")

print(f"Price 3 is ${price3:+,.2f}") #decimal places can also be done at the same time
