student = {}

while True:
    print("\n_____Student Manager App_____")
    print("1. Add student")
    print("2.View students")
    print("3. Check Result")
    print("4.Exit")

    choice = input("Enter your choice: ")

    # add student
    if choice == "1":
        name = input("Enter student name:")
        marks = marks(input("Enter student marks:"))
        student[name] = marks
        print(f"{name}successfully Added")

        elif choice == "2":
        if not student:
            print("No Student Found!")
        else:
            for name, marks in student.items():
                print(name, ":"
                marks)

                elif choice == "3":
                name = input("Enter Student Name")

                if name in studen:
                    marks = student[name]

                    if marks >= 40:
                        print("pass")
                    else:
                        print("FAIL")

                    else:
                    print("Student Not Found!")

                    elif choice == "4":
                    print("Existing.....")

                    break


                else:
                    print("Invalid input!")

        # shita 50