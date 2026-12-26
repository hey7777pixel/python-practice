name = input("enter name : ")
unit = float(input("enter the unit used : "))

if unit <= 100:
    energy = unit * 5 
elif unit <=200:
    energy = 100 * 5 + (unit - 100) * 7
else :
    energy = 100 * 5 + 100 * 7 + (unit - 200) * 10
    
bill = energy + 50

final_bill = bill
if bill > 1000:
    final_bill = bill + bill * 5/100


print("rate = ", energy)
print("the bill : ", bill)
print("the final bill : ", final_bill)




