# encapsulation : -- it is data hiding through the access modifier

# private public and protected
from random import randint
class Bank:
    def __init__(self):
        self.name=input("enter your name : ")
        self.account=randint(100000,999999)
        self.__balance=0
    # def showdetail(self):     # getter  --- used to display private 
    #     print(self.__balance)
    # def setbalance(self,new_balance):
        # self.__balance=new_balance
    def info(self):
        print(f"Name : {self.name}")
        print(f"Account number : {self.account}")
        print(f"balance : {self.__balance}") 
        print("------------------")   

u1=Bank()
u1.info()
# u1.__balance=100  # we cannot update private varialbe we can only update it inside the class and private via class 
# u1.setbalance(100)
# u1.showdetail()
u1.info()
print(u1._Bank__balance)  # this is called name mangling in which we can access the private variable of class from outside the class


# understanding public private and protected 

class Father :
    def __init__(self):
        self.father_name=input("enter father name : ")
        self._balance=int(input("enter father balance : "))
        self.__password=400
    def info(self):
        print(f"Father name : {self.name}")  

class Child(Father):
    def __init__(self):
        super().__init__()
        self.name=input("enter child name : ")
    def info(self):
        print(f"father name : {self.father_name}")  # public variable 
        print(f"child name : {self.name}")  
        print(f"father balance : {self._balance}")   # protected  and 1 underscore show thaat it protected and access only by child class and main class  
        # print(f"father password: {self._Father__password}")   # only acces by main class and shown by 2 underscore and call by like call here

c1=Child()
c1.info()



