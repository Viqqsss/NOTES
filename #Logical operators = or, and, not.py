#Logical operators = or, and, not

#Or at least is true
temp = 32
#is_raining = True

#if temp > 35 or temp < 0 or is_raining: 
   #print("The outdoor event is cancelled")
#else: 
    #print("The outdoor event is still scheduled")

#And both/all must be true
#Not INVERTED
is_sunny = True

if temp>= 28 and is_sunny:
    print("It is hot outside")
    print("It is SUNNY")
elif temp <= 0 and is_sunny:
    print("It is cold outside")
    print("It is SUNNY")
elif 28 > temp > 0 and is_sunny:
    print("It is warm outside")
    print("It is SUNNY")
elif temp>= 28 and not is_sunny:
    print("It is hot outside")
    print("It is CLOUDY")
elif temp <= 0 and not is_sunny:
    print("It is cold outside")
    print("It is CLOUDY")
elif 28 > temp > 0 and not is_sunny:
    print("It is warm outside")
    print("It is CLOUDY")
