balance = 5000
print("1 = check balance")
print("2 = deposit")
print("3 = withdraw")

choice = int(input("enter 1,2 and 3 : "))

if choice == 1 :
    print("your balance = ",balance)
elif choice == 2 :
    amount = float(input("deposit amount : "))
    balance = balance + amount 
    print("your balance = ",balance)
elif choice == 3:
    amount = float(input("withdraw amount : "))
    if amount > balance :
        print("not enough balance ")
    else :
        balance = balance - amount
        print("your balance : ", balance)
else :
    print("invalid choice ")
