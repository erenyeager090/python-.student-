


students = []


# 1. Add Student
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    marks = float(input("Enter marks: "))

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(student)

    print("Student added successfully!")


# 2. Display Students
def display_students():
    if not students:
        print("No student records found!")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", student["marks"])
        print("--------------------------")


# 3. Search Student
def search_student():
    roll_no = input("Enter roll number to search: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# 4. Main Menu
def main():

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


# Start Program
main()

def update_student():
    roll_no = input("Enter roll number to update: ")

    for student in students:
        if student["roll_no"] == roll_no:

            print("Student found!")

            student["name"] = input("Enter new name: ")
            student["marks"] = float(input("Enter new marks: "))

            print("Student updated successfully!")
            return

    print("Student not found!")

def delete_student():
    roll_no = input("Enter roll number to delete: ")

    for student in students:
        if student["roll_no"] == roll_no:

            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")

def main():

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


main()

def calculate_grade():
    roll_no = input("Enter student roll number: ")

    for student in students:
        if student["roll_no"] == roll_no:

            marks = student["marks"]

            if marks >= 90:
                grade = "A"

            elif marks >= 80:
                grade = "B"

            elif marks >= 70:
                grade = "C"

            elif marks >= 60:
                grade = "D"

            else:
                grade = "F"

            print("\nStudent:", student["name"])
            print("Marks:", marks)
            print("Grade:", grade)

            return

    

    load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Grade")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
            save_students()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()
            save_students()

        elif choice == "5":
            delete_student()
            save_students()

        elif choice == "6":
            calculate_grade()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice!")

main()