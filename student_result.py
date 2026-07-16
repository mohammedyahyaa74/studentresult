student = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == '1':
        name = input("Enter student name: ")
        roll_number = input("Enter student roll number: ")
        marks = input("Enter student marks: ")
        student[roll_number] = {'name': name, 'marks': marks}
        print("Student added successfully!")

    elif choice == '2':
        if not student:
            print("No students found.")
        else:
            for roll_number, details in student.items():
                print(f"Roll Number: {roll_number}, Name: {details['name']}, Marks: {details['marks']}")

    elif choice == '3':
        roll_number = input("Enter student roll number to check result: ")
        if roll_number in student:
            if int(student[roll_number]['marks']) >= 40:
                print("Result: Pass")
            else:
                print("Result: Fail")
        else:
            print("Student not found.")

    elif choice == '4':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")