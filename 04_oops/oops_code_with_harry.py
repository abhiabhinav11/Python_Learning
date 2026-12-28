#oops : oops is a programming paradigm based on the concept of "objects", which can contain data and code:

#  data in the form of fields (often known as attributes or properties), and code, in the form of procedures (often known as methods).
#  A feature of objects is that an object's procedures can access and often modify the data fields of the object with which they are associated (objects have a notion of "this" or "self").
# the four pillars of oops are : 1. Abstraction 2. Encapsulation 3. Inheritance 4. Polymorphism
# 1. Abstraction : Abstraction is the process of hiding the implementation details and showing only the functionality to the user. In Python, we can achieve abstraction by using abstract classes and interfaces.
# absract class : An abstract class is a class that cannot be instantiated and is meant to be subclassed. It can contain abstract methods, which are methods that are declared but contain no implementation. In Python, we can create an abstract class by using the abc module.
# main purpose of abstraction is to hide the unnecessary details from the user and to provide a simple interface to the user. It helps in reducing the complexity of the system and increases the efficiency of the system.
# for example :
class AbstractClass:
    def abstract_method(self):
        print("This is an abstract method")

#2. Encapsulation : Encapsulation is the process of wrapping the data (variables) and code (methods) together as a single unit. In Python, we can achieve encapsulation by using classes and objects.   
#  main purpose of encapsulation is to protect the data from unauthorized access and to provide a way to access the data in a controlled manner. It helps in reducing the complexity of the system and increases the efficiency of the system.
# for example :
class Encapsulation:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def get_name(self):
        return self.__name
    def set_name(self,name):
        self.__name=name
    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age=age

#3. Inheritance : Inheritance is a mechanism in which one class acquires the properties (methods and fields) of another class. It provides code reusability and establishes a relationship between different classes.
# for example :
class Parent:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"\nmy name is {self.name} and my age is {self.age}")

#types of inhretance:
# 1.
# 2.
# 3.
# 4.        

#4. Polymorphism : Polymorphism is the ability of an object to take on many forms. It allows us to define methods in the child class with the same name as defined in their parent class. It helps in reducing the complexity of the system and increases the efficiency of the system.
# for exaple : of two classes with same method in child class and parent class
class ParentClass:
    def display(self):
        print("\nThis is a parent class method")
class ChildClass(ParentClass):
    def display(self):
        print("\nThis is a child class method")

class Dog:
    def sound(self):
        print("\nDog barks")
class Cat:
    def sound(self):
        print("\nCat meows")    
    
    
    
    



class Person:
    name="abhi"
    occupation="software engineer"

    def info(self):
        name="harry"
        occupation="data analytics"
        print(f"\nmy name is {name}",end=" ")
        print(f". my occupation is {occupation}")
        print(f"{self.name} friend name is {self.frnd}")

    def friends(self,frnd):
        self.frnd=frnd
        print(f"{self.name} friend name is {self.frnd}")

a=Person()
print(f"\nmy name is {a.name}",end=" ")
print(f". my occupation is {a.occupation}")
a.friends("anand")

b=a.info() # this will call the info method of the Person class and print the name and occupation of the person along with the friend's name.


#using constructor : the constructor is a special method that is automatically called when an object of a class is created. 
#   It is used to initialize the attributes of the class. In Python, the constructor is defined using the __init__() method.


class Student:
    def __init__(self,name,course):
        self.name=name
        self.course=course
    def marks(self,mark):
        self.mark=mark
        print(f"{self.name} is pursing as a role of {self.course} and pass obtain marks {self.mark}")
s1=Student("\nabhi","web developer")        
s2=Student("anand","cyber security")        
s3=Student("pratik","data analyst")        
s3=Student("pratik","data analyst")        
s4=Student("karan","software developer")  
s1.marks(95)      
s2.marks(94)      
s3.marks(99)      
s4.marks(78) 



#decorators : this is a function which takes another function as an argument and extends the behavior of the latter function without explicitly modifying it.

def greet(fx):
    def mfx(*args,**kwargs):   #here *args and **kwargs are used to pass any number of arguments to the function
        # args is used to pass a variable number of non-keyword arguments to a function, while kwargs is used to pass a variable number of keyword arguments to a function.\
        # for example, if you have a function that takes two arguments, you can call it like this: my_function(1, 2) or my_function(a=1, b=2). 
        # In the first case, the arguments are passed as positional arguments, while in the second case, they are passed as keyword arguments.
        #exam of keyword arguments : def my_function(a, b): print(a + b) my_function(a=1, b=2) # Output: 3
        print("\nyour sum is :",end=" ")
        fx(*args,**kwargs)
        print("thank you for using this function")
    return mfx    

@greet
def add(a,b):

    print(a+b)
add(5,6)



# getter  : getter is a method that is used to get the value of an attribute. It is used to access the private attributes of a class.
# setter  : setter is a method that is used to set the value of an attribute.
# both are behave like a property of a class. we can use @property decorator to define a getter method and @<property_name>.setter decorator to define a setter method.


class Employee:
    def __init__(self,name,salary):
        self.__name=name
        self.__salary=salary
    @property
    def get_name(self):
        return self.__name
    @get_name.setter
    def set_name(self,name):
        self.__name=name
    @property
    def get_salary(self):
        return self.__salary

    @get_salary.setter
    def set_salary(self,salary):
        self.__salary=salary

e1=Employee("abhi",50000)
print(f"\nEmployee name is {e1.get_name} and salary is {e1.get_salary}")
e1.set_name="anand"
e1.set_salary=60000
print(f"\nEmployee name is {e1.get_name} and salary is {e1.get_salary}")        


# Inheritance : Inheritance is a mechanism in which one class acquires the properties (methods and fields) of another class. It provides code reusability and establishes a relationship between different classes.


   
class parent:
    def __init__(self,name,age):
        self.name =name
        self.age=age
    def show(self):
        print(f"{self.name} is my name and age is {self.age}")
class child(parent):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def nation(self):
        print(f"{self.name} nation is Indian")            

c1=parent("abhi",56)
c1.show()
c2=child("bab",43)
c2.show()
c2.nation()


#access specifier or access modifier: 
# there is nothing called private in python but  we use double underscore to make not acceceble from outside the class

# but  can be  access indirectly by name mangling method
# single underscore also use to show that this variable or method are protected in compnay also tells that single underscore is treat as private

class Employee:
    def __init__(self):
        self.__name="abhii"
e1=Employee()
# print(e1.__name)       # this will show error not accesible     act like private

print(e1._Employee__name) # this is the name manglish concept by this we can access data


# self : it take object as reference

#staticmethods : there is no need to use self for each method @staticmethod doesnot require self 
# 

class sum:
    def __init__(self,num):
        self.num=num
    def addtonum(self,n):
        self.num=self.num+n 
        return self.num
    
    @staticmethod
    def add(a,b):
        return a+b

s=sum(5)
print(s.addtonum(4))           
print(s.add(55,49))

#instance variable and class variable

class Employee:
    company="IBM"
    i=0
    def __init__(self,name):
        self.name=name
        self.salary=5000    
        self.i+=1
    def show(self):
        print(f"{self.i} .{self.name} salry is {self.salary} and company name is {self.company}")    

e1=Employee("harry")
e1.show()
e2=Employee("abhi")
e2.show()
e3=Employee("purab")
e3.show()

# @classmethod  : used to change in class level not instance 

class Employee:
    company="IBM"
    def __init__(self,name):
        self.name=name
    def show(self):
        print(f"\nmy name is {self.name} and my company name is {self.company}.")

    @classmethod
    def changeCompany(cls,newComp):
        cls.company=newComp   

e1=Employee("ABhi")
e1.show()  
e1.company="TCS"
e1.name="babu"
e1.show()
print(f"{Employee.company}")
e1.changeCompany("Google")
print(f"{Employee.company}")
e2=Employee("heee")
print(Employee.company)

#class method are alternativve constructor 

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    @classmethod
    def from_str(cls , string):
        # name=string.split(",")[0]
        # age=string.split(",")[1]
        name,age=string.split(",")
        return cls(name,int(age))
string="abhi,21"
s1=Student.from_str(string)
print(f"my name is {s1.name} and my current age is {s1.age}")

#dir(): it is used to list all the attributes and methods (including dundur function) which is availbe to the object and 
# it is a useful tool to discover what method you perform 

x=[1,2,3]
print(dir(x))
print("\n",x.__add__)

# __dict__  : what we write in shelf will stored in dictionary

class Person:
    def __init__(self):
        self.name="abhi"
        self.age=21
        self.clg="IEM"
print("\n")
p1=Person()
print(p1.__dict__)  

#help() : this is used to see the details of class methods 
# print(help("\n",p1))


# super(): it is used to take the method of the super class to sub class 

class Students:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(f"your name is {self.name} and your age is {self.age}")
class Employee(Students):
    def __init__(self,name,age,comp):
        super().__init__(name,age)  
        self.comp=comp
    def show(self):
        super().show()
        print(f"your company name is {self.comp}")  
e1=Employee("abhi",21,"IBM")
s1=Students("budhi",22)
print(e1.show())                    
print(s1.show())                    


#Magic and Dunder methods

class Employee:
    def __init__(self):
        self.name="abhi"

    def __len__(self):
        i=0
        for l in self.name:
            i=i+1
        return i
    def __str__(self):
        return f"my name is {self.name}"
    def __repr__(self):
        return f"employee ('{self.name}')"
    def __call__(self):
        print( f"this is the call e()")

e=Employee()
print(len(e)) 
print(str(e))           
print(repr(e))    
e()       


 #method overriding

class Shape:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def area(self):
        return self.x *self.y

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
        super().__init__(radius,radius)
    def area(self):
        return 3.14*super().area()

r=Shape(5,4)
print(r.area())
c=Circle(21)
print(c.area())


#method overloading

class Vector :
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k
    def __str__(self): 
        return f"{self.i}i+{self.j}j+{self.k}k"
    def __add__(self,x):
        return Vector(self.i+x.i,self.j+x.j,self.k+x.k)

v1=Vector(1,2,3)
print(v1)
v2=Vector(4,5,6)
print(v2)
print(v1+v2)   


