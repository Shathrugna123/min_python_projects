
print("STUDENT MANAGEMENT SYSTEM")

students = []

while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("0. Exit")

    try:
        option = int(input("Choose your option: "))
    except ValueError:
        print("Invalid option. Enter a number.")
        continue

    # ADD STUDENT
    if option == 1:
        try:
            student_id = int(input("Enter student ID: "))

            if any(s["id"] == student_id for s in students):
                print("Student ID already exists!")
                continue

            name = input("Enter name: ")
            age = int(input("Enter age: "))
            course = input("Enter course: ")

            s = {
                "id": student_id,
                "name": name,
                "age": age,
                "course": course
            }

            students.append(s)
            print("Student added successfully!")

        except ValueError:
            print("Invalid input!")

    # VIEW STUDENTS
    elif option == 2:
        if not students:
            print("No students found.")
        else:
            for s in students:
                print("\nID:", s["id"])
                print("Name:", s["name"])
                print("Age:", s["age"])
                print("Course:", s["course"])

    # SEARCH STUDENT
    elif option == 3:
        student_id = int(input("Enter student ID: "))

        for s in students:
            if s["id"] == student_id:
                print("Name:", s["name"])
                print("Age:", s["age"])
                print("Course:", s["course"])
                break
        else:
            print("Student not found.")

    # UPDATE STUDENT
    elif option == 4:
        student_id = int(input("Enter student ID to update: "))

        for s in students:
            if s["id"] == student_id:
                try:
                    new_name = input("Enter new name: ")
                    new_age = int(input("Enter new age: "))
                    new_course = input("Enter new course: ")

                    s["name"] = new_name
                    s["age"] = new_age
                    s["course"] = new_course

                    print("Student updated successfully!")
                except ValueError:
                    print("Invalid age.")
                break
        else:
            print("Student not found.")

    # DELETE STUDENT
    elif option == 5:
        student_id = int(input("Enter student ID to delete: "))

        for s in students:
            if s["id"] == student_id:
                students.remove(s)
                print("Student deleted successfully!")
                break
        else:
            print("Student not found.")

    # EXIT
    elif option == 0:
        print("Exiting Student Management System.")
        break

    else:
        print("Invalid option. Choose between 0 and 5.")
