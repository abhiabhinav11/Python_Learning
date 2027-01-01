
# Project 10: CSV Student Data Analyzer

import csv


# Function to read student data from CSV
def read_student_data():

    students = []

    try:
        with open("06_mini_projects/students.csv", "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                student = {
                    "name": row["name"],
                    "python": float(row["python"]),
                    "sql": float(row["sql"]),
                    "excel": float(row["excel"])
                }

                students.append(student)

        return students

    except FileNotFoundError:
        print("Error: students.csv file not found!")
        return []


# Function to calculate student average
def calculate_average(student):

    total = (
        student["python"]
        + student["sql"]
        + student["excel"]
    )

    average = total / 3

    return average


# Function to display all student records
def display_students(students):

    print("\n========== STUDENT RECORDS ==========")

    for student in students:

        average = calculate_average(student)

        print("\nName:", student["name"])
        print("Python:", student["python"])
        print("SQL:", student["sql"])
        print("Excel:", student["excel"])
        print("Average:", round(average, 2))


# Function to find the highest scorer
def find_highest_scorer(students):

    if len(students) == 0:
        print("No student data available.")
        return

    highest = max(students, key=calculate_average)

    print("\n========== HIGHEST SCORER ==========")

    print("Name:", highest["name"])
    print("Average:", round(calculate_average(highest), 2))


# Function to calculate overall class average
def class_average(students):

    if len(students) == 0:
        print("No student data available.")
        return

    total = 0

    for student in students:

        total += calculate_average(student)

    average = total / len(students)

    print("\nClass Average:", round(average, 2))


# Main program
students = read_student_data()

if students:

    while True:

        print("\n========== CSV STUDENT DATA ANALYZER ==========")

        print("1. View All Students")
        print("2. Find Highest Scorer")
        print("3. Calculate Class Average")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":

            display_students(students)

        elif choice == "2":

            find_highest_scorer(students)

        elif choice == "3":

            class_average(students)

        elif choice == "4":

            print("Thank you for using CSV Student Data Analyzer!")
            break

        else:

            print("Invalid choice! Please select between 1 and 4.")

else:

    print("No student records found.")
