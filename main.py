import json

students = []

#ADD STUDENT
def add_std():
    name = input("Enter name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        roll_no = int(input("Enter roll no: "))
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))

    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        return

    if roll_no <= 0:
        print("Roll number must be positive!")
        return

    if age <= 0:
        print("Age must be positive!")
        return

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    student = {
        "name": name,
        "roll_no": roll_no,
        "age": age,
        "marks": marks
    }

    students.append(student)
    save_std()
    print("Student added successfully!")


#VIEW ALL STUDENTS
def view_std():
    if not students:
        print("No student records found!")
        return

    print("\n------ Student Records ------")

    for student in students:
        print("Name:", student["name"])
        print("Roll No:", student["roll_no"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])
        print("-----------------------------")


#SEARCH STUDENT
def search_std():
    try:
        search_roll = int(input("Enter roll number to search: "))

        if search_roll <= 0:
            print("Roll number must be positive!")
            return

    except ValueError:
        print("Invalid input! Enter a valid roll number.")
        return

    for student in students:
        if student["roll_no"] == search_roll:
            print("\n------ Student Found ------")
            print("Name:", student["name"])
            print("Roll No:", student["roll_no"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            print("---------------------------")
            return

    print("Student not found!")


#UPDATE STUDENT
def update_std():
    try:
        roll_no = int(input("Enter Roll No. to update: "))

        if roll_no <= 0:
            print("Roll number must be positive!")
            return

    except ValueError:
        print("Invalid roll number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student Found!")

            name = input("Enter new name: ").strip()

            if not name:
                print("Name cannot be empty!")
                return

            try:
                age = int(input("Enter new age: "))
                marks = float(input("Enter new marks: "))

            except ValueError:
                print("Please enter valid numeric values!")
                return

            if age <= 0:
                print("Age must be positive!")
                return

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100!")
                return

            student["name"] = name
            student["age"] = age
            student["marks"] = marks

            save_std()
            print("Student details updated successfully!")
            return

    print("Student not found!")


#DELETE STUDENT
def delete_std():
    try:
        roll_no = int(input("Enter roll number to delete: "))

        if roll_no <= 0:
            print("Roll number must be positive!")
            return

    except ValueError:
        print("Invalid roll number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_std()
            print("Student deleted successfully!")
            return

    print("Student not found!")


#SAVE STUDENT RECORDS
def save_std():
    try:
        with open("students.json", "w") as file:
            json.dump(students, file, indent=4)

    except OSError:
        print("Error while saving student records!")
        return

    print("Student records saved successfully!")


#LOAD STUDENT RECORDS
def load_std():
    global students

    try:
        with open("students.json", "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid student data format!")

        for student in data:
            if not isinstance(student, dict):
                raise ValueError("Invalid student record!")

            if not all(key in student for key in
                       ("name", "roll_no", "age", "marks")):
                raise ValueError("Incomplete student record!")

        students = data
        print("Student records loaded successfully!")

    except FileNotFoundError:
        print("No saved student records found!")

    except (json.JSONDecodeError, ValueError):
        print("Student records file is invalid or corrupted!")
        students = []

    except OSError:
        print("Error while reading student records!")
        students = []


#MENU
def menu():
    print("\n===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


#MAIN FUNCTION
def main():
    load_std()

    while True:
        menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_std()

        elif choice == "2":
            view_std()

        elif choice == "3":
            search_std()

        elif choice == "4":
            update_std()

        elif choice == "5":
            delete_std()

        elif choice == "6":
            print("Thank you for using Student Record Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
