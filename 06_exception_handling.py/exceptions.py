
#exception handling 

try:
    list=[1,2,3,4,5]
    print(list[1])
    print(list[3])
    print(list[45])
    print(list[4])
except:
    print("some error occurs") 

print("all check done")




# multiple error handling ...
try:
    list=[1,2,3,4,0]
    print(list[1]/list[-1])
    print(list[3])
    print(list[45])
    print(list[4]+"bh")
except IndexError:
    print("index error")
except ZeroDivisionError:
    print("can not divide by zero")        
except:
    print("some error occurs") 

print("all check done")

# else  useed when no error throw
try:
    list=[1,2,3,4,0]
    print(list[1]/list[-1])
    print(list[3])
    print(list[45])
    print(list[4]+"bh")
except IndexError:
    print("index error")
except ZeroDivisionError:
    print("can not divide by zero")        
except:
    print("some error occurs") 
else:
    print("no error throw")    
finally:
    print("print finally section everytime either it is error or not ")    