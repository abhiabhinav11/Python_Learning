# class 

class Details:
    name=""
    age=23

    def __init__(self):    # CONSTUCTOR
        pass

    def input_detail(self):
        self.name=input("enter your name : ")
        self.age=int(input("enter your age : "))
    def detail(self):
        print(f"name = {self.name}")    
        print(f"age = {self.age}")

d1=Details()       # ----> object
d1.input_detail()
d1.detail()  

