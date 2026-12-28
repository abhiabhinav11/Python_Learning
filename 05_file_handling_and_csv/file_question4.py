#FIND EVEN COUNTS

count=0
with open("number.txt","r") as f:
    data=f.read()

    nums=data.split(",")
    for var in nums:
        if(int(var)%2==0):
            count +=1

print(count) 
