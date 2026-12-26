# format of writing dictionary
# dictionary is a collection ok value pair and it is unordered and mutable and indexed and it is written in curly braces and key and value are separated by colon(:) and each key value pair is separated by comma(,)
# key must be unique and immutable
# we can not use list as key but we can use tuple as key
# we can use string, integer, float, tuple as key
dic = {
    "name": "abhi",
    "age": 21,
    21: "umar",
    65.5: "weight",
    "friends": ["ab", "anand", "pratik", "karan"],
    # ["hey","hello"]:"abhi",
    ("hey", "hello"): "abhinav",
    "tuple": (1, 2, 3),
    "dict": {"a": 1, "b": 2},
}
print(dic)
print(type(dic))


# to get from dictionary we can use get

print(
    dic.get("name")
)  # it will return value of name  and did not through error when key not present
print(
    dic["name"]
)  # it will also return value of name but if key not present it through a error

print(dic.get(("hey", "hello")))


r = dic["age"]
print(r)
r = dic.get(
    "age"
)  # if age not present in list it will show not error and also return none not error
print(r)
r = dic.get("hehee")  # hehee key not present in the dictionary dic
print(r)  # return none
print(type(r))  # type is nonetype


# check whether  is key presenty then return result or value other wise say key not present in the dictioary dic

# k=input("enter the key : ")
# result=dic.get(k)
# if result is not None:
# print(result)
# else:
# print("key not present in the dic")
#
# update in dictionary
# when we use existed key and assign a value then it will update on dictionary if that key not found in the dictionary then it will add to the dicitonary
age = dic["age"] = 23
print(age)
dic.update(
    {"marks": 95, "subject": "mathss"}
)  # update method is used to add or update the dictionary and it takes dictionary as argument and it will update the dictionary if key is present and add to the dictionary if key is not present
print(dic)
print()

# add in dictionary

height = dic["height"] = " 6 feet"
print(dic)

# delete in dictionary
del dic[21]  # it will delete the key 21 and its value from the dictioary dic
print(dic)

# del dic
# print(dic) # it will through error because dic is deleted from the memory


dic.pop(
    "name"
)  # it will delete the key name and its value from the dictionary dic and return the value of name
print(dic)


# dic.pop() # it will through error because pop method takes key as argument and if key not present in the dictionary then it will through error
print()
dic.popitem()  # it will delete the last key value pair from the dictionary dic and return the key value pair as tuple
print(dic.popitem())
print(dic)


# extract key values pair from dictioary
print()
key = dic.keys()
print(key)

for k in key:
    print(k)

    # for values
    print(dic[k])
    print()


# it look like key -> value    and items are used to show the (key,value) together in tuple format
item = dic.items()
for i, j in item:
    print(f"{i} -> {j}")


# dictionary nested : this is a dictionary which contains a list as a value and the list contains another dictionary as an element
dic = {
    "abhinav": {
        "name": "abhinav",
        "age": 23,
        "maths": 95,
        "physics": 94,
        "chemistry": 76,
        "English": 78,
        "Music": 99,
    },
    "Anand": {
        "name": "Anand",
        "Age": 23,
        "maths": 85,
        "physics": 84,
        "chemistry": 96,
        "English": 98,
        "Music": 90,
    },
}
print(dic)
print()

print(dic["abhinav"])
print()

print(dic["Anand"])
print()

print(dic["abhinav"]["name"])
print()

print(dic.items())
print()

for name, detail in dic.items():
    print(name)
print()
for name, detail in dic.items():
    print(f"{name} -> {detail}")
print()

for name, detail in dic.items():
    total = (
        detail["physics"]
        + detail["maths"]
        + detail["chemistry"]
        + detail["Music"]
        + detail["English"]
    )
    print(f"{name} -> total marks is : {total} \n percentage is :{total/5}%")


print()
# another dictionaryy

My_dic = {
    "Abhinav": {
        "Name": "abhinav",
        "Gender": "Male",
        "Age": 23,
        "Maths": 95,
        "Physics": 94,
        "Chemistry": 76,
        "English": 78,
        "Music": 99,
        "Marks": [99, 95, 94, 78, 76],
    },
    "Anand": {
        "Name": "Anand",
        "Gender": "Male",
        "Age": 23,
        "Maths": 94,
        "Physics": 96,
        "Chemistry": 73,
        "English": 77,
        "Music": 69,
        "Marks": [94, 96, 73, 77, 69],
    },
    "Anshika": {
        "Name": "Anshikad",
        "Gender": "female",
        "Age": 22,
        "Maths": 96,
        "Physics": 98,
        "Chemistry": 86,
        "English": 84,
        "Music": 79,
        "Marks": [96, 98, 86, 84, 79],
    },
}
print(My_dic)
print()

print(My_dic["Abhinav"])
print(My_dic["Abhinav"])
print(My_dic["Abhinav"])
print()

print("{name}  ---> {detail}")
for name, detail in My_dic.items():
    print(f"{name}  ---> {detail}")
    print()

print("list of names in My_dic")
for name, detail in My_dic.items():
    print(f"{name}")
print()

print("detail")
for name, detail in My_dic.items():
    print(f"{detail}")
    print()

# finding the total and percentage from the list given in Marks key

print(
    "--------finding the total and percentage from the list given in Marks key----------"
)
print()

for name, detail in My_dic.items():
    m = detail["Marks"]
    total = 0
    for i in m:
        total += i
    print(f"{name} -> total marks {total} \npercentage of {name} : {total/len(m)}%")
    print()


# anther easy way by using sum function
print("anther easy way by using sum function")
print()
for name, detail in My_dic.items():
    total = sum(detail["Marks"])
    print(f"{name} -> total marks {total} \npercentage of {name} : {total/5}%")
    print()


# anther dict
dict = {
    "Abhinav": {
        "Name": "abhinav",
        "Gender": "Male",
        "Age": 23,
        "Marks": {
            "Maths": 95,
            "Physics": 94,
            "Chemistry": 76,
            "English": 78,
            "Music": 99,
        },
    },
    "Anand": {
        "Name": "Anand",
        "Gender": "Male",
        "Age": 23,
        "Marks": {
            "Maths": 94,
            "Physics": 96,
            "Chemistry": 73,
            "English": 77,
            "Music": 69,
        },
    },
    "Anshika": {
        "Name": "Anshikad",
        "Gender": "female",
        "Age": 22,
        "Marks": {
            "Maths": 96,
            "Physics": 98,
            "Chemistry": 86,
            "English": 84,
            "Music": 79,
        },
    },
}
print()
print(dict)

print()
print("name of the main dictionay key \n")
for name , detail in dict.items():
    print(name)
print()

print("details of the main dictionay key \n") 
for name , detail in dict.items():
    print(detail)
print()

for name , detail in dict.items():
    print(detail["Marks"])
print()    

for name , detail in dict.items():
    print(list(detail["Marks"].keys()))
print()   

for name , detail in dict.items():
    print(list(detail["Marks"].values()))
print()

print("...........................iteration method loop ised to solve this problem ..................")
for name , detail in dict.items():
    m=list(detail["Marks"].values())
    total=0
    for i in m :
        total+=i
    print(f"{name} --> total={total} ---> Percentage={total/len(m)}%")  
print()

print("........................easy sum method used to do that ....................")
for name , detail in dict.items():
    total=sum(list(detail["Marks"].values()))
    print(f"{name} --> total={total} ---> Percentage={total/5}%")    


# dictionary questions
# make a dictionary of subjects and marks and calculate the percentage of marks obtained by the student
# subject_counts=int(input("enter total number of subjects : "))
# dic={} # empty dictionary

# for i in range(0,subject_counts):
# subject_name=input(f"enter {i+1} subject : ")
# subject_marks=int(input(f"Enter marks of {subject_name} : "))
# dic[subject_name]=subject_marks
# dic.update({subject_name:subject_marks})
#
# print(dic)
# total_marks=0
# item=dic.items()
# for k,v in item:
# print(f"{k} -> {v}")
# total_marks+=v
# print()
# print(f"percentage got : {total_marks/subject_counts}%")


# convet two list of same length to dictioary

l1 = ["name", "age", "marks"]
l2 = ["abhi", "23", "99"]
dic = {}
for k in l1:
    for v in l2:
        if l1.index(k) == l2.index(v):
            dic[k] = v
print(dic)


# another way...
l1 = ["name", "age", "marks"]
l2 = ["abhi", "23", "99"]
dic = {}
for i in range(0, len(l1)):
    dic[l1[i]] = l2[i]

print(dic)


# make a dictionary from the string and count the frequency of each character in the string and store it in the dictionary
name = "abhiabhinaav"
dic = {}
# count=1
# for ch in name:
#     count=1
#     if ch in dic.keys():
#         count=dic[ch]
#         count=count+1
#     dic[ch]=count
# print(dic)

# another simple way...
for ch in name:

    if ch in dic.keys():
        dic[ch] += 1
    else:
        dic[ch] = 1
print(dic)

# give input to the user and check if the key is present in the dictionary or not and print the value of that key if it is present in the dictionary otherwise print key not present in the dictionary

# dic={"name":"abhi","age":23,"marks":95,"subject":"maths"}
# key=input("enter the key to search : ")
# if key in dic:
# print(f"value of {key} is {dic[key]}")
# else:
# print("key not present in the dictionary")
#
# finding highest marks in the dictionary and print the subject name and marks of that subject
dic = {
    "student1": [95, 94, 76, 78, 99],
    "student2": [88, 90, 92, 94, 96],
    "student3": [90, 85, 88, 92, 90],
}


highest_marks = 0
highest_student = ""
for name, marks in dic.items():
    if sum(marks) > highest_marks:
        highest_marks = sum(marks)
        highest_student = name

print(f"Student with highest marks: {highest_student}")
print(
    f"Highest marks: {highest_marks} and percentage: {highest_marks/len(dic[highest_student])}%"
)


# two dictionary and make a new dictionary where if key already present in the new dictionary then add the value of that key otherwise add the key and value to the new dictionary
dic1 = {"a": 1, "b": 2, "c": 3}
dic2 = {"a": 4, "b": 5, "d": 6}
new_dic = {}
for k, v in dic1.items():
    new_dic[k] = v
for k, v in dic2.items():
    if k in new_dic:
        new_dic[k] += v
    else:
        new_dic[k] = v
print(new_dic)


#
