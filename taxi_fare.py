name = input("name : ")
distance = float(input("Distance in km : "))
wait = float(input("waiting time : "))
night = input("night (yes/no) : ")

if distance <= 0 or wait < 0:
    print("invalid input")
else: 
    if distance <= 5 :
     distance_charge = distance * 20
    elif distance <=10:
     distance_charge = 5*20 + (distance - 5)*15
    else :
     distance_charge = 5*20 + 5*15 + (distance - 10)*10

waiting_charge = wait*2 

night_charge = 0
if night == "yes":
    night_charge = distance_charge * 25/100

base_charge = 30
if base_charge <= 0 or waiting_charge < 0 :
   base_charge = 0
else : 
   base_charge = 30
total = distance_charge + waiting_charge + night_charge + base_charge

discount = 0 
if total > 500:
    discount = 50
final_cost = total - discount

print("final_cost : ",final_cost)






