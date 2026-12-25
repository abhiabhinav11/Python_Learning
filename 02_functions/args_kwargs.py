def add(n1,n2,n3):
    total=n1+n2+n3
    print(total)
add(1,2,3)

# this will show error bcz we want only 3 arguments but we provide either 4 , 2 or 1 arguments 
# this problem solution given by *args and **kwargs
# add(2,3,4,6)
# add(1,2)
# add(45)    




# args--- is the argument like when defineing a function we pass parameter so we put args and whrn call function we can give multiple arguments and perform tak on that
#  kwargs -- keyword aruments when we give assigned parameter than it store in kwargs
# args give result in tuple and kwargs give result in dictionary
def add(n1,n2,n3,*args,**kwargs):
    print(f"{n1 = }")
    print(f"{n2 = }")
    print(f"{n3 = }")
    print(f"{args = }")
    print(f"{kwargs = }")
add(1,2,3,4,6,3,4,3,22,3,name="abhi",percentage=56.7,age=23 ) 


#output :
# n1 = 1
# n2 = 2
# n3 = 3
# args = (4, 6, 3, 4, 3, 22, 3)
# kwargs = {'name': 'abhi', 'percentage': 56.7, 'age': 23}

def add(*args):
    print(args)
add([1,2],3,54,[12])    

#output:
# ([1, 2], 3, 54, [12])

