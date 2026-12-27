from random import randint  # directly call randint(range)
import random    # when  using this than call like random.randint(range)
from random import *  # directly call randint(range)
print()
class Bank:
    def __init__(self):
        self.account_number=random.randint(100000,999999)
        # self.account_number=randint(100000,999999)
        self.account_name=input("enter account name : ")
        self.balance=0


    def withdraw(self):
        withdraw=int(input("enter amount to withdraw : "))
        if withdraw>self.balance:
            print("insufficient balance ")
        else :
            self.balance -=withdraw

    def deposite(self):
        deposite=int(input("enter amount to deposite : "))  
        self.balance +=deposite
        
    def show_details(self):
        print(f"Account number : {self.account_number}")              
        print(f"Account name : {self.account_name}")              
        print(f"Balance : {self.balance}")      
        print()        

# b1=Bank()
# b1.show_details()       

banks=[]

def check_acc_no_exist(acc_no:int):
    global banks
    for obj in banks:
        if acc_no==obj.account_number:
            return obj
    return None    


while True:
    print()
    print("enter 1 for add account ")
    print("enter 2 for show account details ")
    print("enter 3 for deposite amount ")
    print("enter 4 for withdraw amount ")
    print("enter 5 for transfer amount")
    print("enter 6 for exit..")
    print()

    n=int(input("enter a valid number : "))
    print()

    if n==1:
        obj=Bank()
        banks.append(obj)
        print(banks)
    elif n==2:
        for obj in banks:
            obj.show_details()    
    elif n==3:
        if len(banks)==0:
            print("add account first ...")
        else :    
            acc_no=int(input("enter your account number where you want to deposite : "))
            for obj in banks:
                if acc_no==obj.account_number:
                    obj.deposite()
                    break
            else:
                print("Invalid account number")    
    elif n==4:
        if len(banks)==0:
            print("add account first ...")
        else :    
            acc_no=int(input("enter your account number from which you want to withdraw : ")) 
            for obj in banks:
                if acc_no==obj.account_number:
                    obj.withdraw()
                    break            
            else:
                print("Invalid account number") 
    elif n==5:
        from_acc_no=int(input("enter account no  from which money transfer : "))
        to_acc_no=int(input("enter account no in which money transfer : "))
        from_acc_obj=check_acc_no_exist(from_acc_no)
        to_acc_obj=check_acc_no_exist(to_acc_no)
        if from_acc_obj !=None and to_acc_obj !=None:
            transfer_amount=int(input("enter amount to tranfer : "))
            if transfer_amount >from_acc_obj.balance:
                print("Insufficient balance")
            else :
                from_acc_obj.balance -=transfer_amount
                to_acc_obj.balance +=transfer_amount 
        else:
            print("account does not exist ")           
    elif n==6:
        break
    else:
        print("you enter Invalid Number")
