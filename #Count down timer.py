#Count down timer
import time

my_time = int(input('Enter the time in seconds: '))

#for x in range(0,my_time):
    #print(x) #Serves as our count down
    #time.sleep(1) #Program will sleep for a number of time

print("TIMES UP")

for x in range(my_time, 0, -1):
    seconds  =  x % 60
    minutes = int(x / 60) % 60
    hours =  int(x / 3600) # %24 because we don't have days

    print(f"{hours:02}:{minutes:02}:{seconds:02}") #we can't go above 60, modulus operator gives remainder
   #this serves as 0 padding
    time.sleep(1) #Program will sleep for a number of time

print("TIMES UP")


