balance = 3000
spent_today = 0
print("1 = balance")
print("2 = add money")
print("3 = spend money")

choice = int(input("choose 1,2 and 3 : "))
if choice == 1:
    print("your balance : ",balance)
elif choice == 2 :
    amount = float(input("deposit / add  amount : "))
    if amount <= 0 :
        print("invalid amount")
    else :
     balance = balance + amount
     print("new amount : ", balance)
elif choice == 3:
    amount = float(input("withdraw amount  : "))
    if amount > balance:
        print("not enough balance ")
    elif amount > 1000:
        print("daily limit exceeded")
    else :
        balance = balance - amount
        print("new balance : ",balance)
else :
    print("invalid input")
        


