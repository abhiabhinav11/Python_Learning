class Students:
    def __init__(self):
        self.name=input("ENTER YOUR NAME : ")
        self.age=int(input("enter your age : "))
    def show_detail(self):
        print(f"Name : {self.name}")    
        print(f"Age : {self.age}")    
    def change_name(self,new_name):
        self.name=new_name
s1=Students()
s1.show_detail()
s1.change_name("anand")
s1.show_detail()            