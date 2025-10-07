# Simple To-Do List

tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print(f"Task '{task}' added!")
    elif choice == '2':
        if tasks:
            print("\nTo-Do List:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        else:
            print("No tasks!")
    elif choice == '3':
        if tasks:
            print("\nTo-Do List:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                index = int(input("Enter task number to remove: ")) - 1
                if 0 <= index < len(tasks):
                    removed = tasks.pop(index)
                    print(f"Task '{removed}' removed!")
                else:
                    print("Invalid task number!")
            except ValueError:
                print("Enter a valid number!")
        else:
            print("No tasks to remove!")
    elif choice == '4':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")






