#file handling used to access file and perform like read , write and append 

# f=open("file.txt","r")
# # print(f.read())    

# # print(f.read(5))
# # print(f.readline())
# # print(f.readline())
# print(f.readlines())

# f.close()
# f=open("file.txt","w")
# f.write("hello dear\n my name is abhhii")
# f.close()

with open("file.txt","r") as f :

    x=f.read()
    # print(x)
    for ch in x:
        print(ch)
    print()    
    for line in f:
        print(line ,end=" ")

#  
# 
filename=input("enter file name without extension ..")
filename=filename+".txt" 
with open(filename,"w") as f:
    while True:
        sentence=input("enter your sentence  : ")

        if sentence=="q" or  sentence=="Q":
            break
        f.write(sentence)
        f.write("\n")

#  append

with open("hello.txt","a") as f:
    f.write("\ni am abhii")
    f.write("\n a new linee")



# 
