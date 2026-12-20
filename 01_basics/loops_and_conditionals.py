

# Conditional Statements in Python


marks = 75

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

elif marks >= 40:
    print("Grade D")

else:
    print("Fail")



# Student pass or fail checker

marks = float(input("Enter your marks: "))

if marks >= 40:
    print("Congratulations! You passed.")

else:
    print("Sorry! You failed.")



# Nested if statement

attendance = 80
fees_paid = True

if attendance >= 75:

    print("Attendance requirement satisfied.")

    if fees_paid:
        print("Fees paid. You can appear for the exam.")

    else:
        print("Please pay your fees.")

else:
    print("Attendance is too low.")



# Match-case statement

choice = int(input("Enter your choice (1-3): "))

match choice:

    case 1:
        print("You selected Addition.")

    case 2:
        print("You selected Subtraction.")

    case 3:
        print("You selected Multiplication.")

    case _:
        print("Invalid choice.")


# Loops in Python

# Example 1: Print numbers from 1 to 5

for number in range(6):
    print(number)

for number in range(1, 11):
    print(number)

# Example 1: Print odd numbers from 1 to 20
for i in range(1, 21, 2):
    print(i)

# Example 2: Print even numbers from 1 to 20
for i in range(2, 21, 2):
    print(i)

# Example 3: Print the multiplication table of 5
for i in range(1, 11):
    print(5, "x", i, "=", 5 * i)  


# while Loop in Python
# A while loop repeats a block of code as long as a condition is True.

# Example 1: Print numbers from 1 to 5

number = 1

while number <= 5:
    print(number)
    number += 1     

# 1. Understand break
# break immediately terminates the entire loop, even if the loop condition is still True.    
# 
# 

for number in range(1, 11):

    if number == 5:
        break

    print(number)

print("Loop finished") 


# 2. Understand continue
# continue skips the current iteration and moves to the next iteration.

for number in range(1, 6):

    if number == 3:
        continue

    print(number)


# Example 1: Nested for loop

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j) 


# 4. Pattern printing
# Nested loops are commonly used to print patterns

# Example 2: Square pattern
for i in range(1, 5):
    for j in range(1, 5):
        print("*", end=" ")
    print()

# Example 3: Triangle pattern
# 
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()

# 5. Number pattern

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# Repeated number pattern
for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()

# Decreasing star pattern
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()  

# Right-aligned triangle

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()   

# enumerate() in Python
# The enumerate() function adds a counter to an iterable and returns it as an enumerate object.
students = ["Amit", "Rahul", "Priya", "Neha"]

for index, name in enumerate(students):
    print(index, name)        

# Start counting from 1
# By default, indexes start at zero. We can change that:

students = ["Amit", "Rahul", "Priya", "Neha"]

for index, name in enumerate(students, start=1):
    print(index, name)


# zip() in Python
# The zip() function combines two or more iterables (like lists or tuples) element-wise, creating pairs of elements from each iterable.

students = ["Amit", "Rahul", "Priya", "Neha"]
marks = [85, 90, 78, 92]

for name, mark in zip(students, marks):
    print(name, mark)


# Using three lists
names = ["Amit", "Rahul", "Priya"]
ages = [20, 21, 19]
cities = ["Kolkata", "Delhi", "Mumbai"]

for name, age, city in zip(names, ages, cities):
    print(name, age, city)   

# Important: Different list lengths
# By default, zip() stops when the shortest iterable ends.

names = ["Amit", "Rahul", "Priya"]
marks = [85, 90]

for name, mark in zip(names, marks):
    print(name, mark)

# output:
# Amit 85
# Rahul 90

# for-else and while-else
# Python allows us to use else with a loop.

# The else block executes when the loop finishes normally, without being terminated by break.

# 1. for-else example
for number in range(1, 6):
    print(number)
else:
    print("Loop completed successfully")

# when we use break then else not print 
for number in range(1, 6):

    if number == 3:
        break

    print(number)

else:
    print("Loop completed successfully")    

# while-else example
number = 1

while number <= 3:
    print(number)
    number += 1
else:
    print("While loop completed")


# Exercise 1: Sum of numbers from 1 to 10

total = 0

for number in range(1, 11):
    total = total + number

print("Sum:", total)

# count the even number and odd number from 1 to 20

even_count=0
odd_count=0

for i in range(1,21):
    if i%2==0:
        even_count+=1
    else:
        odd_count+=1
print(f"odd number in 1 to 20 : {odd_count}")            
print(f"even number in 1 to 20 : {even_count}")  

# Find the largest number using a for loop

numbers = [12, 45, 7, 89, 23]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest number:", largest)

# Reverse a number using a while loop
number = 12345
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

print("Reversed number:", reverse)

# Multiplication table using a for loop

number = 5

for i in range(1, 11):
    result = number * i
    print(number, "x", i, "=", result)

# 1. Takes numbers from 1 to 20.
# 2. Counts even and odd numbers.
# 3. Calculates their total sum.
# 4. Finds the largest number.    

numbers = range(1, 21)

even_count = 0
odd_count = 0
total = 0
largest = 0

for number in numbers:

    total += number

    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

    if number > largest:
        largest = number

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
print("Total sum:", total)
print("Largest number:", largest)