#For loops = execute a block of code a fixed number of times
# also applicable to while loops
for x in range(1,11,): 
    print(x)

for x in reversed(range(1,11,)): #count down
    print(x)

for x in range(1,11,2): #count by twos
    print(x)

#Recall how you can iterate over a string

credit_card = '1234-5678-9012-3456'

for x in credit_card: 
    print(x)

for x in range(1,21):
    if x == 13:
        continue # to skip over a iteration
    else:
        print(x)

for x in range(1,21):
    if x == 13:
        break # to skip over a iteration
    else:
        print(x)