
# Project 4: To-Do List Application

# Store all tasks in a list
tasks = []


# Function to display the menu
def show_menu():
    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("================================")


# Function to add a task
def add_task():
    task = input("Enter your task: ")

    tasks.append({
        "name": task,
        "completed": False
    })

    print("Task added successfully!")


# Function to view all tasks
def view_tasks():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\nYour Tasks:")

    for index, task in enumerate(tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{index}. {task['name']} - {status}")


# Function to mark a task as completed
def complete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number to complete: "))

    if 1 <= task_number <= len(tasks):

        tasks[task_number - 1]["completed"] = True

        print("Task marked as completed!")

    else:
        print("Invalid task number!")


# Function to delete a task
def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number to delete: "))

    if 1 <= task_number <= len(tasks):

        removed_task = tasks.pop(task_number - 1)

        print("Deleted task:", removed_task["name"])

    else:
        print("Invalid task number!")


# Main application
while True:

    show_menu()

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")

