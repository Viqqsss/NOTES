#string

name = input('Enter your full name: ')
phone_number = input("Enter your number: ")

result = len(name)
new_res = name.find(" ") #First
n_res = name.rfind("o") #Last occurence
name = name.capitalize() #First caps
name = name.upper() #ALL CAPS
name = name.lower()
dig_result = name.isdigit() #If a string contains only digits, boolean
alp_result = name.isalpha() #Only alphabetical characters, SPACE is not included
ph_res = phone_number.count("-") #How many characters in a string
p_res = phone_number.replace("-", " ") #Replaces all instances with a new character if blank "" then it removes the dashes entirely 

help(str) #can give all the methods/functions

print(result)
print(new_res)
print(n_res)
print(dig_result)
print(ph_res)