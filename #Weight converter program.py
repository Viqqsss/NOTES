#Weight converter program

weight = float(input("Enter your weight:"))
unit = str(input("Kilograms or Pounds? (K or P):"))

if unit == "K":
    weight *= 2.205
    unit = "Lbs."
    print(f"Your weight is {round(weight,2)} {unit}") 
elif unit == "P":
    weight /= 2.205
    unit = "Kgs."
    print(f"Your weight is {round(weight,2)} {unit}") 
else: 
    print(f"Your {unit} is not valid")


