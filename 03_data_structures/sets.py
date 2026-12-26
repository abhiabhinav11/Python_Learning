# sets : it is unordered and mutable and store unique values
# it does not have index and position 

set_a={1,2,3,4,5,5,5}
set_b={5,4,3,6,8,6}
print(f"set_a : {set_a}")
print(f"set_b : {set_b}")


# only iterarate like  this not like range(start,end)
print("finding elements of set_a ")
for i in set_a:
    print(i)

#Type casting  : remove duplicacy of the list we can use set beacuse it store only unique values
print("convert list to set to remove duplicates by using :'type casting '")
list1=[1,2,3,5,6,84,3,6,8,53,1,2,3]
a=set(list1)
new_list=(a)
print(new_list)  

#union : used to join two sets and with unique value 
#intersection : used to take common value of two sets
print()
set_a={1,2,3,4,5,5,5}
set_b={5,4,3,6,8,6}
print(f"Union of set_a and set_b : {set_a.union(set_b)}")
print(f"Intersection of set_a and set_b : {set_a.intersection(set_b)}")

#finding common elements from two lists:
print()
list1=[1,2,3,4,5,6]
list2=[2,3,4,77,8,9]
a=set(list1)
b=set(list2)
c=a.intersection(b)
d=list(c)
print(f"common elements from two lists : {d}")


#EMPTY SETS 
# SET={} --- THIS IS DICTIONARY NOT EMPTY SET

empty_set=set()
print(type(empty_set))

#add--- we can add in set but if the element already present then it will not add because of unique and also not give any error
#remove -- we can remove in set but if the element not exist then it will through ann  error
a={1,2,3,4,5,6}
a.add(7)
print(a)
a.remove(5)
print(a)
# a.remove(100)    # ---> since 100 is not present in set a so it will through an error

# finding that no is present in set yes or No

set_a={1,2,3,4,5,6,7}
num=int(input("enter your number :"))
found=False
for i in set_a:
    if i==num:
        found=True
if found==True:
    print("yes")
else:
    print("No")    
        
#SHORTCUT ...
if num in set_a:
    print("yes")
else:
    print("No")


#finding common from the two lists
print()
list1=[1,2,3,4,5,6]
list2=[2,3,4,77,8,9]

print(list(set(list1) & set(list2)))  # one liner
print(list(set(list1) | set(list2)))  # for union 

print(list(set(list1).intersection(set(list2))))  # one liner 

a=set(list1)
b=set(list2)
c=a.intersection(b)
print(list(c))

print()

#finding common from three list :
list1=[1,2,3,4,5,6] 
list2=[2,3,4,77,8,9]
list3=[3,4,6,8]

print(list(set(list1) & set(list2) & set(list3)))  # esy one liner

a=set(list1).intersection(set(list2))
result=a.intersection(set(list3))
print(list(result))

#to remove all elemets from set 
my_set={1,2,3,54,5,6}
my_set.clear()
print(my_set)

#find the length of the set

my_set={1,2,3,4,6,6,64,4}
a=len(my_set)    # remove dupliacte and then give length of the set
print(a)   

count=0
for i in my_set:
    count+=1
print(count)   

#two sets is something common on this then print something common in this and tell what is common othewise ssay nothing is common

set_a={1,2,3,4,5,5,5}
set_b={5,4,3,6,8,6}

result=set_a.intersection(set_b)
if len(result)==0:
    print("nothing common on these 2 sets ")
else :
    print("somthing common on this 2 sets ")
    print(result)    

#wrte a program where the element in set 1 not in set 2 
# 
set_a={1,2,3,4,5,5,5}
set_b={5,4,3,6,8,6}

result=set_a.difference(set_b)
if len(result)==0:
    print("everything in set_a also in set_b")
else:
    print("someting in set_a which are not present in set_b :")
    print(result)    


# ask a string from the user and remove the duplicate from the string and resturn a new string which has nothing s=common in 
#that order does not matter

my_string=input("enter your string i will remove the duplicater of that string : ")
set_a=set()
set1=set(my_string)
result=" ".join(set1)
print("new_string : -->",result)
for ch in my_string:
    set_a.add(ch)
print(set_a)
new_string=""
for ch in set_a:
    new_string+=ch +" "
print("new string another way : --> ",new_string)
