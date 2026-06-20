schedule = []

while True:
    print("\n===== TIME MANAGEMENT SYSTEM =====")
    print("1. Add Task")
    print("2. View Schedule")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        task = input("Enter task name: ")
        time = input("Enter task time (e.g., 09:00 AM): ")

        schedule.append({"task": task, "time": time})
        print("Task added successfully!")

    elif choice == "2":
        if len(schedule) == 0:
            print("No tasks scheduled.")
        else:
            print("\n===== YOUR SCHEDULE =====")
            for i, item in enumerate(schedule, start=1):
                print(f"{i}. {item['task']} - {item['time']}")

    elif choice == "3":
        print("Exiting Time Management System...")
        break

    else:
        print("Invalid choice. Please try again.")