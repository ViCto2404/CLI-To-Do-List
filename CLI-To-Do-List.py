tasks = []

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
    print(f"Task '{Task_text}' added.")

def see_task():
    #show all saved tasks
    if not tasks:
        print("No hay tareas pendientes.")
    else:
        print("\n--- Lista de tareas ---")
        for i, task in enumerate(tasks, start=1):
            estado = "[X]" if task["Done"] else "[ ]"
            print(f"{i}. {estado} {task['Task']}")

def mark_task_completed():
    #mark a task as completed
    see_task()
    if not tasks:
        print("No hay tareas pendientes.")
        return
    number_of_task = int(input("Enter the number of the task to mark as completed: "))
    if 1 <= number_of_task <= len(tasks):
        tasks[number_of_task - 1]["Done"] = True
        print(f"Task '{tasks[number_of_task - 1]['Task']}' marked as completed.")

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
        #In this part go the function 4
        elif opcion == "5":
            print("Leaving the program. See you later!")
            break
        else:
            print("Non -valid option. Please try again.")
        
if __name__ == "__main__":
    main()