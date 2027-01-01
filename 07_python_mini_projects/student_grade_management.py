
#  Student Grade Management System

# Store student records
students = []


# Function to calculate grade
def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "F"


# Function to add a student
def add_student():

    name = input("Enter student name: ")

    print("Enter marks for 3 subjects:")

    marks = []

    for i in range(1, 4):

        mark = float(input(f"Subject {i}: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            return

        marks.append(mark)

    student = {
        "name": name,
        "marks": marks
    }

    students.append(student)

    print("Student added successfully!")


# Function to display all students
def view_students():

    if len(students) == 0:
        print("No student records available.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:

        total = sum(student["marks"])

        average = total / len(student["marks"])

        grade = calculate_grade(average)

        print("\nStudent Name:", student["name"])
        print("Marks:", student["marks"])
        print("Total Marks:", total)
        print("Average:", round(average, 2))
        print("Grade:", grade)


# Function to find highest scorer
def highest_scorer():

    if len(students) == 0:
        print("No student records available.")
        return

    highest = max(
        students,
        key=lambda student: sum(student["marks"]) / len(student["marks"])
    )

    print("\nHighest Scoring Student:", highest["name"])

    average = sum(highest["marks"]) / len(highest["marks"])

    print("Average Marks:", round(average, 2))


# Function to find lowest scorer
def lowest_scorer():

    if len(students) == 0:
        print("No student records available.")
        return

    lowest = min(
        students,
        key=lambda student: sum(student["marks"]) / len(student["marks"])
    )

    print("\nLowest Scoring Student:", lowest["name"])

    average = sum(lowest["marks"]) / len(lowest["marks"])

    print("Average Marks:", round(average, 2))


# Main application
while True:

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Find Highest Scorer")
    print("4. Find Lowest Scorer")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":

        add_student()

    elif choice == "2":

        view_students()

    elif choice == "3":

        highest_scorer()

    elif choice == "4":

        lowest_scorer()

    elif choice == "5":

        print("Thank you for using Student Management System!")
        break

    else:

        print("Invalid choice! Please select between 1 and 5.")
