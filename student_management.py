students = {}

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        roll = input("Enter Roll Number: ")

        if roll in students:
            print("Student already exists!")

        else:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            marks = float(input("Enter Marks: "))

            students[roll] = {
                "name": name,
                "age": age,
                "marks": marks
            }

            print("Student Added Successfully!")

    elif choice == "2":

        if not students:
            print("No Students Found!")

        else:
            for roll, data in students.items():
                print("\nRoll:", roll)
                print("Name:", data["name"])
                print("Age:", data["age"])
                print("Marks:", data["marks"])

    elif choice == "3":

        roll = input("Enter Roll Number: ")

        if roll in students:
            print("Student:", students[roll])
        else:
            print("Student Not Found!")

    elif choice == "4":

        roll = input("Enter Roll Number: ")

        if roll in students:
            students[roll]["name"] = input("Enter New Name: ")
            print("Student Updated Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "5":

        roll = input("Enter Roll Number: ")

        if roll in students:
            del students[roll]
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "6":

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")