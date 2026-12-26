name = input("owner name : ")
hello = input("vehcial car/bike : ")
passes = input("monthly pass (yes/no) : ")
minutes = int(input("minute : "))
hours = minutes/60
print("hours = ",hours)
cost = 0
if hello!= "car" and hello != "bike" :
    print("invalid input")


if hello == "car" and hours <= 2:
    cost = 30 * hours
elif hello == "car" and hours > 2:
    cost = 30 * 2 + (hours - 2) * 20

else :
    if hello == "bike" and hours <= 2:
        cost = 10 * hours
    elif hello == "bike" and hours > 2:
        cost = 10 * 2 + (hours - 2)* 5

if hello == "bike " and hours <= 0 :
    print("invalid input ")
    

if hello == "car" and hours <= 0:
    print("invalid inoput")


if hello == "car":
    max_fee = 200
else :
    max_fee = 80

if cost > max_fee:
    cost = max_fee 
print("before taxes " , cost)
cost = cost + cost * 18/100
print("final cost after taxes ",cost)    

     


    







     

