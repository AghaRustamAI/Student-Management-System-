

students = []   



def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student added successfully!\n")



def view_students():
    if not students:
        print("No students found.\n")
        return

    for s in students:
        print(f"Roll: {s['roll']} | Name: {s['name']} | Age: {s['age']} | Course: {s['course']}")
    print()



def search_student():
    roll = input("Enter roll number to search: ")

    for s in students:
        if s["roll"] == roll:
            print("Student Found:")
            print(s)
            return

    print("Student not found.\n")



def delete_student():
    roll = input("Enter roll number to delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted.\n")
            return

    print("Student not found.\n")



def update_student():
    roll = input("Enter roll number to update: ")

    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["age"] = input("Enter new age: ")
            s["course"] = input("Enter new course: ")
            print("Student updated.\n")
            return

    print("Student not found.\n")



while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice\n")