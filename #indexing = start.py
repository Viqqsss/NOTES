#indexing = [start : end : step]

credit_number = "1234-5678-9012-3456"

print(credit_number[0]) #If i need the 1st character
print(credit_number[:2]) #This checks what's the second digit, 
print(credit_number[5:9]) #2nd set of 4 digits
print(credit_number[5:]) #You can do it on the opppsoite
print(credit_number[-1]) #Remember it wraps around the text
print(credit_number[-3])

#step
print(credit_number[::2]) #prints every second character

last_digits = credit_number[-4] 
print(last_digits)

credit_number = credit_number[::-1] #Read the numbers in reverse 