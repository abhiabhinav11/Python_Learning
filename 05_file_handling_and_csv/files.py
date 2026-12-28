#step to read a file and close a file  

f=open("demo.txt","r")
# data=f.read()    #  data=f.read(11)   we cam also give parameter of index how much we index till character print of file
# print(data)
# print(type(data))

line1=f.readline()    # here also  f.readline(11)  we give index to decide how much character we want from line one from file 
print(line1)

print ("line break ennd...")

data=f.read()        # here we see that we use read line then one line previously readed then entire read command f.read() only read next entire line .
print(data)

f.close()

