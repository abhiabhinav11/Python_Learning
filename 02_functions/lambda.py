# it is annonymous function help to do the task 

even_odd=lambda x: print("even") if x%2==0 else print("odd") 
even_odd(5)
even_odd(4)

# this is return so we have to store 
sum=lambda x,y,z: x+y+z
total=sum(2,3,4)
print(total)

# this directly print total sum
sum=lambda x,y,z: print(x+y+z)
sum(2,3,4)

#make a list of 0 to that input numer

ranges=lambda n : [i for i in range(0,n+1)]  # cannot put name as range give error
a=ranges(12)
print(f"{a = }")
print(a)


#
