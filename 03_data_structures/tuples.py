
#  Introduction to Tuples

# A tuple is a collection of multiple items.
# Tuples are ordered and immutable.
# Immutable means we cannot change tuple elements
# after creating the tuple.

student = ("Abhinav", 21, "Computer Science")

print("Student Details:", student)



# 2. Accessing Tuple Elements


# Tuple indexing starts from 0.
# Index 0 represents the first element.

print("First Element:", student[0])
print("Second Element:", student[1])
print("Third Element:", student[2])



# 3. Negative Indexing

# Negative indexing starts from the end.
# -1 represents the last element.
# -2 represents the second-last element.

print("Last Element:", student[-1])
print("Second Last Element:", student[-2])



# 4. Tuple Slicing


# Slicing allows us to access a portion of a tuple.
# Syntax: tuple[start:end]
# The ending index is not included.

numbers = (10, 20, 30, 40, 50, 60)

print("Elements from index 1 to 3:", numbers[1:4])
print("First Three Elements:", numbers[:3])
print("Last Three Elements:", numbers[-3:])



# 5. Tuple Length

# len() returns the total number of elements.

print("Tuple Length:", len(numbers))


# 6. Loop Through a Tuple

# A for loop accesses each element one by one.

fruits = ("Apple", "Banana", "Mango", "Orange")

print("Available Fruits:")

for fruit in fruits:
    print(fruit)


# 7. Checking if an Element Exists

# The 'in' operator checks whether an element
# exists inside the tuple.
# It returns True or False.

print("Is Mango available?", "Mango" in fruits)
print("Is Grapes available?", "Grapes" in fruits)


# 8. Tuple Count Method

# count() returns how many times an element
# appears inside a tuple.

marks = (80, 90, 75, 80, 85, 80)

print("Number of times 80 appears:", marks.count(80))


# 9. Tuple Index Method

# index() returns the position of the first
# occurrence of an element.

print("Position of 75:", marks.index(75))


# 10. Creating a Tuple with One Element

# A comma is necessary when creating a
# single-element tuple.

single_element = ("Python",)

print("Single Element Tuple:", single_element)
print("Data Type:", type(single_element))


# 11. Tuple Packing

# Packing means storing multiple values
# together inside a tuple.

student_info = "Abhinav", 21, "Kolkata"

print("Packed Tuple:", student_info)


# 12. Tuple Unpacking

# Unpacking means assigning tuple elements
# to separate variables.

name, age, city = student_info

print("Name:", name)
print("Age:", age)
print("City:", city)


# 13. Tuple Concatenation

# The + operator joins two tuples.
# It creates a new tuple.

tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)

combined_tuple = tuple1 + tuple2

print("Combined Tuple:", combined_tuple)


# 14. Tuple Repetition

# The * operator repeats tuple elements.

repeated_tuple = ("Python",) * 3

print("Repeated Tuple:", repeated_tuple)


# 15. Tuple Immutability

# Tuples cannot be modified after creation.
# The following code would produce a TypeError.
#
# numbers[0] = 100
#
# To change values, we can convert the tuple
# into a list, modify the list, and convert
# it back into a tuple.

original_tuple = (10, 20, 30)

temporary_list = list(original_tuple)

temporary_list[0] = 100

modified_tuple = tuple(temporary_list)

print("Original Tuple:", original_tuple)
print("Modified Tuple:", modified_tuple)


# 16. Tuple with Different Data Types

# A tuple can contain different data types.

mixed_tuple = ("Abhinav", 21, 85.5, True)

print("Mixed Tuple:", mixed_tuple)


# 17. Nested Tuples

# A nested tuple is a tuple inside another tuple.

students = (
    ("Abhinav", 85),
    ("Rahul", 90),
    ("Priya", 95)
)

print("First Student:", students[0])
print("First Student Name:", students[0][0])
print("First Student Marks:", students[0][1])


# 18. Minimum, Maximum and Sum

# min() returns the smallest value.
# max() returns the largest value.
# sum() calculates the total of numeric elements.

numbers = (10, 20, 30, 40, 50)

print("Minimum Value:", min(numbers))
print("Maximum Value:", max(numbers))
print("Sum of Numbers:", sum(numbers))


# 19.Example: Student Marks

# Store student marks inside a tuple.
# Calculate the total and average marks.

student_marks = (85, 90, 78, 88, 95)

total_marks = sum(student_marks)

number_of_subjects = len(student_marks)

average_marks = total_marks / number_of_subjects

print("Student Marks:", student_marks)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)


