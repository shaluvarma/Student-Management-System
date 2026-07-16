import json

# ---------------- LOAD STUDENTS ----------------

try:
    with open("students.json", "r") as file:
        students = json.load(file)
except:
    students = []

# ---------------- NEXT ID ----------------

if len(students) == 0:
    next_id = 1001
else:
    next_id = max(student["id"] for student in students) + 1


# ---------------- ADD STUDENT ----------------

def add_student():

    global next_id

    # ---------- Name Validation ----------
    while True:

        name = input("Enter Name: ").strip()

        if name == "":
            print("Name cannot be empty.")

        elif not name.replace(" ", "").isalpha():
            print("Name should contain only letters.")

        else:
            break

    # ---------- Age Validation ----------
    while True:

        try:

            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be greater than 0.")

            elif age > 120:
                print("Enter a valid age.")

            else:
                break

        except ValueError:
            print("Please enter numbers only.")

    # ---------- Course Validation ----------

    courses = ["AIML", "IT", "CSE", "AIDS"]

    while True:

        print("\nAvailable Courses")
        print("1. AIML")
        print("2. IT")
        print("3. CSE")
        print("4. AIDS")

        course = input("Enter Course: ").upper()

        if course in courses:
            break

        else:
            print("Invalid Course!")

    # ---------- Duplicate Check ----------

    for s in students:

        if s["name"].lower() == name.lower():

            print("Student already exists.")
            return

    # ---------- Create Student ----------

    student = {

        "id": next_id,
        "name": name,
        "age": age,
        "course": course

    }

    students.append(student)

    next_id += 1

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("\nStudent Added Successfully!\n")


# ---------------- VIEW STUDENTS ----------------

def view_students():

    if len(students) == 0:
        print("No students available.")
        return

    print("-" * 55)
    print(f"{'ID':<8}{'NAME':<15}{'AGE':<10}{'COURSE'}")
    print("-" * 55)

    for student in students:

        print(f"{student['id']:<8}{student['name']:<15}{student['age']:<10}{student['course']}")

    print("-" * 55)

# ---------------- SEARCH BY NAME ----------------

def search_student():

    search_name = input("Enter Student Name: ")

    found = False

    for student in students:

        if search_name.lower() == student["name"].lower():

            print("\nStudent Found")
            print("----------------------")
            print("ID     :", student["id"])
            print("Name   :", student["name"])
            print("Age    :", student["age"])
            print("Course :", student["course"])
            print("----------------------")

            found = True
            break

    if not found:
        print("Student not found.")


# ---------------- SEARCH BY ID ----------------

def search_by_id():

    while True:

        try:
            search_id = int(input("Enter Student ID: "))
            break

        except ValueError:
            print("Please enter numbers only.")

    found = False

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found")
            print("----------------------")
            print("ID     :", student["id"])
            print("Name   :", student["name"])
            print("Age    :", student["age"])
            print("Course :", student["course"])
            print("----------------------")

            found = True
            break

    if not found:
        print("Student not found.")


# ---------------- DELETE STUDENT ----------------

def delete_student():

    while True:

        try:
            delete_id = int(input("Enter Student ID to Delete: "))
            break1002
            

        except ValueError:
            print("Please enter numbers only.")

    found = False

    for student in students:

        if delete_id == student["id"]:

            students.remove(student)

            with open("students.json", "w") as file:
                json.dump(students, file, indent=4)

            print("Student Deleted Successfully.")

            found = True
            break

    if not found:
        print("Student not found.")


# ---------------- UPDATE STUDENT ----------------

def update_student():

    while True:

        try:
            update_id = int(input("Enter Student ID to Update: "))
            break

        except ValueError:
            print("Please enter numbers only.")

    found = False

    for student in students:

        if update_id == student["id"]:

            print("\nLeave blank if you don't want to change a field.")

            new_name = input("Enter New Name: ").strip()
            new_age = input("Enter New Age: ").strip()
            new_course = input("Enter New Course: ").upper().strip()

            if new_name != "":
                student["name"] = new_name

            if new_age != "":
                student["age"] = int(new_age)

            if new_course != "":
                student["course"] = new_course

            with open("students.json", "w") as file:
                json.dump(students, file, indent=4)

            print("Student Updated Successfully.")

            found = True
            break

    if not found:
        print("Student not found.")
        
        #-------------Search by id----------------
        
def search_by_id():

    search_id = int(input("Enter Student ID: "))

    found = False

    for student in students:

        if student["id"] == search_id:

            print("----------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])

            found = True
            break

    if not found:
        print("Student not found.")
        
# ---------------- TOTAL STUDENTS ----------------

def total_students():

    print("\n---------------------------")
    print("Total Students :", len(students))
    print("---------------------------")


# ---------------- STATISTICS ----------------

def statistics():

    course_count = {}

    for student in students:

        course = student["course"]

        if course in course_count:
            course_count[course] += 1
        else:
            course_count[course] = 1

    print("\n------ COURSE STATISTICS ------")

    if len(course_count) == 0:
        print("No students available.")

    else:
        for course, count in course_count.items():
            print(f"{course} : {count}")


# ---------------- SORT STUDENTS ----------------

def sort_students():

    if len(students) == 0:
        print("No students available.")
        return

    sorted_students = sorted(students, key=lambda student: student["name"].lower())

    print("-" * 55)
    print(f"{'ID':<8}{'NAME':<15}{'AGE':<10}{'COURSE'}")
    print("-" * 55)

    for student in sorted_students:

        print(f"{student['id']:<8}{student['name']:<15}{student['age']:<10}{student['course']}")

    print("-" * 55)


# ---------------- MAIN MENU ----------------

while True:

    print("\n" + "=" * 40)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Search By ID")
    print("7. Total Students")
    print("8. Statistics")
    print("9. Sort Students")
    print("10. Exit")

    choice = input("Enter your choice: ")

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
        search_by_id()

    elif choice == "7":
        total_students()

    elif choice == "8":
        statistics()

    elif choice == "9":
        sort_students()

    elif choice == "10":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
        
        