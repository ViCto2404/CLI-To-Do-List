import json as js

FILE_TASK = 'task.json'
tasks = []

def save_task():
    with open(FILE_TASK, 'w') as file:
        js.dump(tasks, file, indent=4)
        print("Task saved successfully")

def upload_task(file_name):
    try:
        with open(file_name, 'r') as file:
            return js.load(file)
    except FileNotFoundError:
        print("File no found")
        return []
        

def show_menu():
    #show the options menu
    print("\n--- Task manager ---")
    print("1. Add task")
    print("2. See tasks")
    print("3. Mark task as completed")
    print("4. Delete task")
    print("5. Exit")

def add_task():
    #add a new task to the task list
    Task_text = input("Enter the task: ")
    new_task = {"Task": Task_text, "Done": False}
    tasks.append(new_task)
    save_task()
    print(f"Task '{Task_text}' added.")

def see_task():
    #show all saved tasks
    tasks = upload_task(FILE_TASK)
    if not tasks:
        print("There are no pending task")
    else:
        print("\n--- To-Do List ---")
        for i, task in enumerate(tasks, start=1):
            estado = "[X]" if task["Done"] else "[ ]"
            print(f"{i}. {estado} {task['Task']}")

def mark_task_completed():
    #mark a task as completed
    see_task()
    if not tasks:
        print("There are no pending task")
        return
    number_of_task = int(input("Enter the number of the task to mark as completed: "))
    if 1 <= number_of_task <= len(tasks):
        tasks[number_of_task - 1]["Done"] = True
        save_task()
        print(f"Task '{tasks[number_of_task - 1]['Task']}' marked as completed.")

def delete_task():
    see_task()
    number_of_task = int(input("Enter the number of the task you want to delete: "))

    if 1 <= number_of_task <= len(tasks):
        task_eliminated = tasks.pop(number_of_task - 1)
        save_task()
        print(f"The task {task_eliminated["Task"]} was eliminated")

tasks = upload_task(FILE_TASK)

def main():
#Main Program Function
    while True:
        show_menu()
        opcion = input("Select an option: ")

        if opcion == "1":
            add_task()
        elif opcion == "2":
            see_task()
        elif opcion == "3": 
            mark_task_completed()
        elif opcion == "4":
            delete_task()
        elif opcion == "5":
            save_task()
            print("Leaving the program. See you later!")
            break
        else:
            print("Non -valid option. Please try again.")
        
if __name__ == "__main__":
    main()