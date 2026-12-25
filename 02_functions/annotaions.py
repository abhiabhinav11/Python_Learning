# annotation help to understand the program what the input is and what is return

def add(num1 : int , num2 : int ) ->int:
    return num1 + num2
total=add(3,4)
print(total)

def details(name:str,age:int,percentage:float)->None:
    print(name)
    print(age)
    print(percentage)
details("abhi",23,98.4)    


# after hover you can understand that it return something like int , str , float or None
a=[5,4,2,6,1,3,1]
a.sort()    # it return nothing so if you want to print then got None as result 
print(a)
counts=a.count(1)  # count return int so need to store in an variable and then print it or directly also we can print it 
print(counts)


from typing import *
def total_list(a:list[int])->int:
    total=sum(a)
    return total
a=[12,3,4,5,3]
total=total_list(a)
print(total)

