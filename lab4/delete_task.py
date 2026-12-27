def delete_task(tasks):
    for i, task in enumerate(tasks, 1):
        print(i, task)

    try:
        index = int(input("Enter task number to delete: "))
        tasks.pop(index - 1)
        print("Task deleted successfully!")
    except (ValueError, IndexError):
        print("Invalid task number")
