#string methods

my_string="abhi abhinav"
count=my_string.count("a")
print(count)
print(my_string.startswith("ab"))
print(my_string.endswith("av"))
i=my_string.index("i")
print(i)
f=my_string.find("z")
print(f) # -1 if not found
r= my_string.replace("abhi","AB")
print(r)

my_string="@@@ABhinav ji @@@"
s=my_string.strip("@") #remove @ from both sides of a sting
print(s)


# string questions

# wap to find no of alphabets in a string

# first way ....
name = "abhiabhinav11"
count = 0
for ch in name:
    if ch.isalpha():
        count = count + 1
print(count)
# second way....
count = 0
for ch in name:
    i = ord(ch)  # convert character into ascii value
    if (i >= 65 and i <= 90) or (i >= 97 and i <= 123):
        count = count + 1
print(count)

# count the no of uppercase and lowercase letter in a string
print()
name = "AbhiABhinav11"
uppercase = 0
lowercase = 0

for ch in name:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
print(uppercase)
print(lowercase)

print()
name = "AbhiABhinav11"
uppercase = 0
lowercase = 0
for ch in name:
    i = ord(ch)
    if i >= 65 and i <= 90:
        uppercase += 1
    elif i >= 97 and i <= 122:
        lowercase += 1
print(uppercase)
print(lowercase)

# convert lower case to upper case without using

name = "ABhiAbhinav11"
result = ""
for ch in name:
    asci = ord(ch)
    if asci >= 95 and asci <= 122:
        new_asci = asci - 32
        char = chr(new_asci)  # chr used to convert ascii to charcter string
        result += char
    else:
        result += ch
print(result)

# count the space of a string
name = "Abhi Abh  inav 11   "
count = 0
for ch in name:
    if ch == " ":
        count += 1
print(count)


# split is used to split the string into list of words

a = "Abhi Abhinav 11"
b = a.split()  # split the string into list of words
print(b)  # ['Abhi', 'Abhinav', '11']

# join is used to join the list of words into string
c = " ".join(str(i) for i in b)  # join the list of words into string and in list all elements must be string so we use str(i) for i in b
print(c)  # Abhi Abhinav 11


#write a program to revverse a string

my_string="abhi abhinav"
b=my_string.split()  #['abhi','abhinav']
b.reverse()           #['abhinav','abhi']
c=" ".join(b)
print(c)

#make first ch of each word to capital 

name="abhi abhinav"
b=name.split()
c=" ".join(i.capitalize() for i in b)
print(c)

#convert hello world to olleh dlrow
name="Hello World"
a=name.split()
b=" ".join(i[::-1] for i in a)
print(b)

#convert camelCase to snake_case
print()
name="abhiAbhinavSinghJiBabu"
result=[]
for ch in name:
    if ch.isupper():
        ch="_"+ch.lower()
        result+=ch
    else:
        result+=ch 
output="".join(result)         
print(output)          

