from student_manager import StudentManager

manager = StudentManager()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Name: ")
        age = input("Age: ")
        department = input("Department: ")
        manager.add_student(name, age, department)

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        name = input("Enter Name: ")
        manager.search_student(name)

    elif choice == "4":
        name = input("Student Name: ")
        age = input("New Age: ")
        department = input("New Department: ")
        manager.update_student(name, age, department)

    elif choice == "5":
        name = input("Student Name: ")
        manager.delete_student(name)

    elif choice == "6":
        break

    else:
        print("Invalid Choice")