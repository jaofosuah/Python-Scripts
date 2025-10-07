import os
def load_tasks():
    tasks = []
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            tasks = [line.strip() for line in file if line.strip()]
    return tasks

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def main():
    tasks = load_tasks()
    
    while True:
        print("\nTo-Do List:")
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        
        print("\nOptions: [1] Add Task, [2] Remove Task, [3] Exit")
        choice = input("Enter your choice (1-3): ")
        
        if choice == "1":
            task = input("Enter a new task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task added!")
        elif choice == "2":
            if tasks:
                try:
                    num = int(input("Enter task number to remove: ")) - 1
                    if 0 <= num < len(tasks):
                        removed_task = tasks.pop(num)
                        save_tasks(tasks)
                        print(f"Removed task: {removed_task}")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Please enter a valid number!")
            else:
                print("No tasks to remove!")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


