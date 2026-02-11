tasks = []

print("1.Add  2.View  3.Update  4.Delete  5.Exit")
choice = input("Enter choice: ")

if choice == "1":
    tasks.append(input("Enter task: "))
    print("Task added.")

elif choice == "2":
    if len(tasks) == 0:
        print("No tasks.")
    else:
        for i in range(len(tasks)):
            print(i+1, "-", tasks[i])

elif choice == "3":
    if len(tasks) == 0:
        print("No tasks to update.")
    else:
        for i in range(len(tasks)):
            print(i+1, "-", tasks[i])
        num = int(input("Task number to update: "))
        tasks[num-1] = input("Enter new task: ")
        print("Task updated.")

elif choice == "4":
    if len(tasks) == 0:
        print("No tasks to delete.")
    else:
        for i in range(len(tasks)):
            print(i+1, "-", tasks[i])
        num = int(input("Task number to delete: "))
        tasks.pop(num-1)
        print("Task deleted.")

elif choice == "5":
    print("Goodbye!")

else:
    print("Invalid choice.")