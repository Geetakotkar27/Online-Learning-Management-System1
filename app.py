print("ONLINE LEARNING MANAGEMENT SYSTEM")

courses = []

while True:
    print("\n----- LMS MENU -----")
    print("1. Add Course")
    print("2. View Courses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        course = input("Enter course name: ")
        courses.append(course)
        print("Course added successfully!")

    elif choice == "2":
        print("\nAvailable Courses:")
        for course in courses:
            print(course)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid choice!")
