#nested_loop 
    #outer loop:
        #inner loop:
rows = int(input('Enter number of rows:'))
columns = int(input('Enter number of columns: '))
symbol = input('Enter a symbol to use:')

for x in range(rows):
    for y in range(columns):
        print(symbol, end='')  #Counting the numbers one to nine in 3 iterations
    print()

