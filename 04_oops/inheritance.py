# There are 5 types of inheritance in Python.
# • Single Inheritance --- A child class inherits from one parent class.
# • Multiple Inheritance --- A child class inherits from two or more parent classes.
# • Multilevel Inheritance --- A child class inherits from a parent class, which itself inherits from another parent class (forming a chain).
# • Hierarchical Inheritance --- Multiple child classes inherit from a single parent class.
# • Hybrid Inheritance --- A combination of two or more of the inheritance types listed above within the same program.


# • Single Inheritance --- A child class inherits from one parent class.

class Abhinav:
    def height(self):
        self.height=int(input("enter your height : "))
        print(f"height : {self.height}")
class Anand(Abhinav):    # here anand take property of abhinav  
    def detail(self):
        self.name="anand"
        self.heightt=self.height 
        print("----------------")
        print(self.name)
        print(self.heightt)
d1=Anand()
d1.height()
d1.detail() 


# • Multiple Inheritance --- A child class inherits from two or more parent classes.


class Abhinav:
    def height(self):
        self.height=int(input("enter your height : "))
        print(f"height : {self.height}")
class Anand():
    def detail(self):
        self.name="anand"
        self.age=int(input("enter your age : ")) 
        self.car="BMW"
        print("----------------")
        print(self.name)
        print(self.age)
        print(self.car)
class pratik(Anand,Abhinav):    # here pratik take property of both ABhinav and Anand
    def show_info(self):
        print("Multiple Inheritanace .....")
        self.height()
        self.detail()
        print("all done baby")
d1=pratik()
d1.show_info()

# • Multilevel Inheritance --- A child class inherits from a parent class, which itself inherits from another parent class (forming a chain).

class Abhinav:
    def height(self):
        self.height=int(input("enter your height : "))
        print(f"height : {self.height}")
class Anand(Abhinav):   # here anand take property of abhinav  
    def detail(self):
        self.height()
        self.name="anand"
        self.age=int(input("enter your age : ")) 
        self.car="BMW"
        print("----------------")
        print(self.name)
        print(self.age)
        print(self.car)
class pratik(Anand):    # here pratik take property of Anand
    def show_info(self):
        print("Multilevel Inheritanace .....")
        self.detail()
        print("all done baby")
d1=pratik()
d1.show_info()

# • Hierarchical Inheritance --- Multiple child classes inherit from a single parent class.


class Abhinav:
    def height(self):
        self.height=int(input("enter your height : "))
        print(f"height : {self.height}")
class Anand(Abhinav):   # here anand take property of abhinav  
    def detail(self):
        self.height()
        self.name="anand"
        self.age=int(input("enter your age : ")) 
        self.car="BMW"
        print("----------------")
        print(self.name)
        print(self.age)
        print(self.car)
class pratik(Abhinav):    # here pratik take property of Anand
    def show_info(self):
        print("hierarchical Inheritanace .....")
        self.height()
        print("all done baby")
d1=pratik()
d1.show_info()

# • Hybrid Inheritance --- A combination of two or more of the inheritance types listed above within the same program.

class Abhinav:
    def height(self):
        self.height=int(input("enter your height : "))
        print(f"height : {self.height}")
class Anand(Abhinav):   # here anand take property of abhinav  
    def detail(self):
        self.height()
        self.name="anand"
        self.age=int(input("enter your age : ")) 
        self.car="BMW"
        print("----------------")
        print(self.name)
        print(self.age)
        print(self.car)
class pratik(Abhinav):    # here pratik take property of Anand
    def show_info(self):
        # self.height()
        print("all done baby")
class rudra(pratik):
    def color(self):
        print("Hybrid Inheritance ...")
        self.height()
        self.show_info()
        self.color="black"
        print(self.color)
c1=rudra()
c1.color()        

