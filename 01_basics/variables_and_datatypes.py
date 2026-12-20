
# My first Python learning program

name = "Abhinav"
age = 21
height = 5.8
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))




# Practice questions

college = "IEM"
year = 3
percentage = 85.5
is_learning_python = True

print(type(college))
print(type(year))
print(type(percentage))
print(type(is_learning_python))



# Taking input from the user

name = input("Enter your name: ")
age = input("Enter your age: ")

print("Your name is:", name)
print("Your age is:", age)

print(type(name))
print(type(age))



age = int(input("Enter your age: "))

print(age)
print(type(age))




# Type conversion

# String to integer
age = "21"
age = int(age)
print(age, type(age))

# Integer to float
number = 10
number = float(number)
print(number, type(number))

# Integer to string
marks = 95
marks = str(marks)
print(marks, type(marks))

# Float to integer
price = 99.99
price = int(price)
print(price, type(price))




# Practice: Student marks

marks = input("Enter your marks: ")

marks = float(marks)

print("Your marks:", marks)
print("Data type:", type(marks))



# Arithmetic operators

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)  # take left number and divide it by right number and round down to nearest integer
print("Remainder:", a % b)
print("Power:", a ** b)



# Comparison operators

a = 10
b = 5

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater:", a > b)
print("Less:", a < b)
print("Greater or Equal:", a >= b)
print("Less or Equal:", a <= b)




# Logical operators

attendance = 80
fees_paid = True

print("Exam eligibility:", attendance >= 75 and fees_paid)

print("Eligible by at least one condition:",
    attendance >= 75 or fees_paid)

print("Fees not paid:", not fees_paid)


# Assignment operators

x = 10
print("Original value:", x)

x += 5
print("After addition:", x)

x -= 3
print("After subtraction:", x)

x *= 2
print("After multiplication:", x)

x /= 4
print("After division:", x)



# Membership operators

fruits = ["apple", "banana", "mango", "orange"]

print("Is apple available?", "apple" in fruits)

print("Is grapes available?", "grapes" in fruits)

print("Is grapes unavailable?", "grapes" not in fruits)

# Membership operators with strings

name = "Abhinav"

print("Is A present?", "A" in name)
print("Is z present?", "z" in name)



# Identity operators
#  == checks whether two values are equal.
#  is checks whether two variables refer to the same object.
a = [10, 20, 30]
b = [10, 20, 30]
c = a

print("a == b:", a == b)
print("a is b:", a is b)

print("a is c:", a is c)
print("a is not b:", a is not b)


# Operator Precedence in Python
# 1	    ()	Parentheses
# 2    	**	Power
# 3	     *, /, //, %	Multiplication, division
# 4	     +, -	Addition, subtraction
# 5	    Comparisons	>, <, ==, etc.
# 6 	not	Logical NOT
# 7 	and	Logical AND
# 8 	or	Logical OR


# Operator precedence

print(10 + 5 * 2)

print((10 + 5) * 2)

print(20 - 4 / 2)

print(2 ** 3 * 2)

print(10 > 5 and 5 < 2)

