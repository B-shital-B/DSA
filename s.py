student = {}

while True:
    print("\n_____Student Manager App_____")
    print("1. Add student")
    print("2. View students")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add student
    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))
        student[name] = marks
        print(f"{name} successfully added")

    # View students
    elif choice == "2":
        if not student:
            print("No Student Found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # Check result
    elif choice == "3":
        name = input("Enter Student Name: ")
        if name in student:
            marks = student[name]
            if marks >= 40:
                print("Pass")
            else:
                print("FAIL")
        else:
            print("Student Not Found!")

    # Exit
    elif choice == "4":
        print("Exiting.....")
        break

    else:
        print("Invalid input!")


        """conditional-implement logic
loops-menu sys
dictionary-to store data

teacher
1.add stu
2.view all students
3.check result
4.exit"""