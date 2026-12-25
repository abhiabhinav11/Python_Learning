# wap to write 3 favourite movie and add them in a list

# movie1=input("enter first fav. movie : ")
# movie2=input("enter second fav. movie : ")
# movie3=input("enter third fav. movie : ")

# list=[movie1,movie2,movie3]
# print(list)

list =[]
list.append(input("enter first movie"))
list.append(input("enter second movie"))
list.append(input("enter third movie"))
print(list)

#sort your list
list.sort()
print(list)

#count no repeated

print(list.count("a"))

# remove
list.remove("a")
print(list)

#insert
list.insert(2,"b")
print(list)


# add element at the end of the list 

list.append("d")
print(list)

#remove elemet at a  index

list.pop(0 )
print(list)

# tell list is pelidrome or nott

list=[1,2,1]
copy_list=list.copy()
copy_list.reverse()
if(copy_list==list):
    print("palindrome")
else:
    print("not a palindrome")    


# list Comprehension : it is used to create a new list from an existing list or any other iterable object. It is a concise way to create lists in Python.



my_list=[i  for i in range(1,31)]   # this show what to show in list in each step so it print total 30 elements
print(f"\nrange 1 to 30  {my_list} \n")

my_list=["even" for i in range(1,31)] # this show what to show in list in each step so it print total 30 elements
print(f"\nprint even for all  {my_list} \n")

my_list=[11 for i in range(1,31)]  # this show what to show in list in each step so it print total 30 elements
print(f"\nprint 11 for all {my_list} \n")

my_list=["even" if i%2==0 else "odd"  for i in range(1,31)]   # this show what  to show in list in each step so it print total 30 elements
print(f"\nprint odd and even  {my_list} \n")

my_list=[i for i in range(1,31) if i%2==0]      # then show that when i%2==0 satify then store in the list  and print only even number
print(f"\nprint only divisible when 2  {my_list} \n")

start=int(input("enter the starting number :"))
end=int(input("enter the ending number :"))
my_list=[i for i in range(start,end+1) if i%2==0 and i%3==0] # this show what  to show in list in each step so it print total 30 elements
print(f"\nprint when divisible by 2 and 3 both {my_list} \n")



# make a list and remove all the duplicates of the list 

# list1=[11,12,13,14,14,14,15,15,15,15,15,16,17,18,19,20]
# result=[]
# for i in list1:
    # if i not in result:
        # result.append(i)
# print(result)


# make a list then ask a number from user and the number present in the list then print the number present at index no this otherwise show -1 not present

# list1=[11,12,13,14,14,14,15,15,15,15,15,16,17,18,19,20]
# num=int(input("enter your number : "))
# for i in range(0,len(list1)):
    
    # if num == list1[i]:
        # print(f" yes, the {num} present  at index {i} ")
        # break
    # elif num not in list1:
        # print(f"No , {num} is not present in the list") 
        # break 
        #   
# other way simple
# if num in list1:
    # index=list1.index(num)
    # print(f"{num} index is {index}")

# else:
    # print("-1")
    # 
    # 

#take 10 input from the user and make this in a list and then create a new list and make sure new list in the reverse order
# list1=[]
# for i in range(0,11):
    # num=int(input(f"enter the {i} index number : "))
    # list1.append(num)
# print(list1)
# result=[]
# for i in range(len(list1)-1,-1,-1):
    # result.append(list1[i])
# print(result)


# simple way
# list1=[1,2,3]
# result=list1.copy()
# result.reverse()
# print(result)

# wap to find the averge of the list numbers
# list1=[1,2,3,4,5,6,7,8,9,10]
# total=0
# for i in list1:
    # total=total+i
# print(f"the average is {total/len(list1)}")    
# 

# wap to find the nnumber of occerence and the highest occurence of the list
# 
# list1=[1,2,3,5,5,5,6,7,7,8,8,9]
# result=[]
# for i in list1:
    # if i not in result:
        # result.append(i)
# 
# highest_occ_ele=0
# highest_occ=0
# for num in result:
    # c=list1.count(num)
    # print(f"{num} occurs {c} times")
    # if c>highest_occ:
        # highest_occ=c
        # highest_occ_ele=num
# print(f"highest occ of {highest_occ_ele} is {highest_occ}")        
# 

# from two diff list make a new list where both list elements contains without duplicate value

list1=[1,2,3,4]
list2=[3,4,5,6]

#one way..
# result=list1+list2
# new_list=[]
# for i in result:
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)

#other way..
# result=[]
# for i in list1:
    # if i not in result:
        # result.append(i)
# for i in list2:
    # if i not in result:
        # result.append(i)
# print(result)   
# 
# 
# for common elements in both the list without duplicacy
# list1=[1,2,3,4,5]
# list2=[3,4,5,6,7]             
# result=[]
# for num in list1:
    # if num in list2:
        # if num not in result:
            # result.append(num)
# print(result)            

#wap to find a second largest element of the list without sorting

# list1=[1,2,76,5,6,97,80,4]
# lar_ele=float("-inf")    # largest element by default is - infinite
# sec_lar_ele=float("-inf")
# for num in list1:
    # if num >lar_ele:
        # sec_lar_ele=lar_ele
        # lar_ele=num
    # elif num>sec_lar_ele and num < lar_ele:
        # sec_lar_ele=num    
# print(f"the largest element is {lar_ele} and second largest element are {sec_lar_ele}")        
# 

# take a list and give the product of each elements of the list

# list1=[1,2,3,4,5,6,7,8,9,10]
# product=1
# for i in list1:
    # product=product*i
# print(product)    

# wap to find all the prime number in the list
# list1=[1,2,3,4,5,6,7,8,9,10]
# result=[]

# for num in list1:
    # factor=0
    # for i in range(1,num+1):
        # if num%i==0:
            # factor+=1

    # if factor==2:
        # print(f"{num} is Prime number")  
        # result.append(num)          
# print(result)

# wap to split a list in two two halves

# list1=[1,2,3,4,5,6,7,8,9,10]
# list2=[]
# list3=[]
# N=int(len(list1)/2)
# for i in range(0,N):
    # list2.append(list1[i])
# for i in range(N,len(list1)):
    # list3.append(list1[i])
# print(list2)
# print(list3)

# wap to swap the first to last element of the list

# list1=["abhi",1,2,43,"hey"]

#one way..
# result=[]
# for i in list1:
#     result.append(i)
# n=len(list1)    
# result[0]=list1[n-1]
# result[len(result)-1]=list1[0]
# print(list1)
# print(result)




# my_list=[12,23,345,54,56,12,12,43]
# old=int(input("enter your old number : "))
# new=int(input("enter your new number : "))
# for i in range(0,len(my_list)):
#   if my_list[i]==old:
#     my_list[i]=new
# print(my_list)


# my_list=[12,23,345,54,56,12,12,43]
# new_list=[]
# for i in range(0,len(my_list)):
#   if my_list[i]%2==1:
#     new_list.append(my_list[i])
# print(new_list)

# seperate even and odd list
# my_list=[12,23,345,54,56,12,12,43]
# even=[]
# odd=[]
# for i in range(0,len(my_list)):
#   if my_list[i]%2==0:
#     even.append(my_list[i])
#   else:
#     odd.append(my_list[i])
# print(f"even list is : {even}")
# print(f"odd list is : {odd}")

# seperate even and odd list
# my_list=[12,23,345,54,56,12,12,43]
# even=[]
# odd=[]
# for i in my_list:
#   if i%2==0:
#     even.append(i)
#   else:
#     odd.append(i)
# print(f"even list is : {even}")
# print(f"odd list is : {odd}")

# #no divisible by user input then extract this
# my_list=[12,23,345,54,56,12,12,43]
# new_list=[]
# a=int(input("enter the number which divisible list you want :"))
# for i in my_list:
#   if i%a==0:
#     new_list.append(i)

# print(new_list)

# #merge two list each other
# l1=[1,2,3,4,5]
# l2=[6,7,8,9,0]

# l=[]
# for i in  l1:
#   l.append(i)
# for i in  l2:
#   l.append(i)
# print(l)


# #merge two list each other

# l1=[1,2,3,4,5]
# l2=[6,7,8,9,0]
# l=l1+l2
# print(l)

# l1=[1,2,3,4,5]
# l2=[6,7,8,9,0]
# l1.append(l2)
# print(l1)
# l1=[1,2,3,4,5]
# l2=[6,7,8,9,0]
# l1.extend(l2)
# print(l1)
