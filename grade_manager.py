
# Student records storage
students = []


# Function to calculate grade
def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# Function to add a student
def add_student():

    # Get student name
    while True:

        name = input("Enter student name: ").strip()

        if name == "":
            print("Name cannot be empty. Try again.")
        else:
            break

    # Get student mark
    while True:

        mark_input = input("Enter student mark (0-100): ")

        try:
            mark = int(mark_input)

            if mark < 0 or mark > 100:
                print("Invalid mark! Enter between 0 and 100.")
            else:
                break

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    # Store student details
    student = {
        "name": name,
        "mark": mark
    }

    students.append(student)

    print("Student added successfully!")


# Testing add_student function
# Testing add_student function

add_student()
add_student()
add_student()


# Function to display student results
def show_results():

    # Check whether students are available
    if not students:
        print("No student records found!")
        return

    # Display table heading
    print("\n========== STUDENT RESULTS ==========")
    print(f"{'Name':<15} {'Mark':<10} {'Grade':<10}")
    print("-" * 35)

    total = 0
    highest = students[0]["mark"]
    lowest = students[0]["mark"]

    # Display each student's details
    for student in students:

        name = student["name"]
        mark = student["mark"]

        grade = get_grade(mark)

        print(f"{name:<15} {mark:<10} {grade:<10}")

        total += mark

        if mark > highest:
            highest = mark

        if mark < lowest:
            lowest = mark

    # Calculate class average
    average = total / len(students)

    # Display summary
    print("-" * 35)
    print(f"Average: {average:.1f}     Highest: {highest}     Lowest: {lowest}")

print("\nStudent Records:")
print(students)
show_results()
