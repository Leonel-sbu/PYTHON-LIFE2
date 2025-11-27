#  TO DO LIST

tasks = []

while True:
    print("\n1. View | 2. Add | 3. Remove | 4. Exit")
    choice = input("Choose: ")
    
    if choice == "1":
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    
    elif choice == "2":
        task = input("Task: ")
        tasks.append(task)
    
    elif choice == "3":
        num = int(input("Task number: "))
        tasks.pop(num-1)
    
    elif choice == "4":
        break