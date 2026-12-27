
import random 
class Bank:
    def __init__(self):
        self.acc_number=random.randint(100000,999999)
        self.acc_name=input("enter your Account Name : ")
        self.phone=int(input("enter phone no : "))
        self.balance = 0
        
    def deposite(self):
        deposite=int(input("enter amount you want to deposite : "))
        self.balance+=deposite

    def withdraw(self):
        withdraw=int(input("enter amount you withdraw : "))
        if withdraw>self.balance:
            print("insufficient balance")
        else :
            self.balance -=withdraw
            print(f"your available balnce is : {self.balance}")
    
    def show_balance(self):
        print(f"balance : {self.balance}")
    
    def show_detail(self):
        print(f"Account Number : {self.acc_number}")        
        print(f"Account Name : {self.acc_name}")  
        print(f"phone no. : {self.phone}")  
        print(f"Balance : {self.balance}")  
        print() 

# b1=Bank()
# b1.show_detail()
# b1.deposite() 
# b1.show_balance()
# b1.withdraw()
# b1.show_balance()
# b1.show_detail()
banks=[]
while True:
    print("\nenter 1 for add account ")
    print("enter 2 for bank details")
    print("enter 3 for deposite ")
    print("enter 4 for withdraw")
    print("enter 5 for exit")
    
    n=int(input("enter the valid number : "))
    print()

    if n==1:
        obj=Bank()
        banks.append(obj)
        print(banks)
    elif n==2:
        if len(banks)==0:
            print("No account exist yet create a new account ")
        else:
            for account in banks:
                account.show_detail()
    elif n==3:
        if len(banks)==0:
            print("no account created yet ")
        else:
            acc_no=int(input("enter your acc no : "))
            for obj in banks :
                if acc_no==obj.acc_number:
                    obj.deposite() 
                break
    elif n==4:
        if len(banks)==0:
            print("no account exist")
        else :
            acc_no=int(input("enter your acc no : "))
            for obj in banks:
                if acc_no==obj.acc_number:
                    obj.withdraw()        
    elif n==5:
        break
    else:
        print("Invalid number ")        


