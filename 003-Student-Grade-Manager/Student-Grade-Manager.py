# Student Grade Manager
# ------------------------------------------------------------
# Allows a teacher to add students, record their grades (0‑100),
# view individual averages, and display all students' averages.
# Grades are stored as lists inside a dictionary.
# ------------------------------------------------------------

grades = {}  # key = student name, value = list of integer scores


def add_student():
    """Add a new student with an empty list of grades, if they don't already exist."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return

    if name in grades:
        print("Student already exists.")
    else:
        grades[name] = []
        print("Student added successfully!")


def add_grade():
    """Ask for a student name and a grade (0‑100). If the student is new, offer to create them first."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty. Returning to menu.")
        return

    # If student doesn't exist, ask whether to create them
    if name not in grades:
        create = (
            input("Student not found. Would you like to add them first? (yes/no): ")
            .strip()
            .lower()
        )
        if create == "yes":
            add_student()  # creates the student with an empty list
            # After adding, we need to fall through to the grade entry.
            # There's a tiny edge case: if the user later changes their mind
            # inside add_student, the student still gets created. That's okay.
        else:
            print("Returning to menu.")
            return

    # Now the student definitely exists, so ask for the grade
    while True:
        grade_str = input(f"Enter grade for {name} (0-100): ").strip()
        if not grade_str.isdigit():
            print("Please enter a whole number (digits only).")
            continue

        grade = int(grade_str)
        # Fool‑proof: check the range
        if 0 <= grade <= 100:
            grades[name].append(grade)
            print("Grade added successfully!")
            break
        else:
            print("Grade must be between 0 and 100. Try again.")


def get_average(name):
    """
    Return the average of the student's grades as a float rounded to 2 decimals.
    If the student has no grades yet, return a descriptive string.
    """
    # grades[name] is guaranteed to exist when this is called
    student_grades = grades[name]
    if student_grades:  # non‑empty list
        average = round(sum(student_grades) / len(student_grades), 2)
        return average
    else:
        return f"{name} has no grades yet."


def display_all():
    """Print every student and their average (or 'no grades' message)."""
    if grades:
        print("--- All Students ---")
        for idx, student in enumerate(grades, start=1):
            # get_average returns either a number or a string, both print nicely
            print(f" - {idx} - {student}: {get_average(student)}")
    else:
        print("No students in the system.")


# ---------- Main menu loop ----------
while True:
    # Inner loop: validate menu choice
    while True:
        choice = input("""Student Grade Tracker
- 1. Add student
- 2. Add grade
- 3. Display student average
- 4. Display all students with averages
- 5. Quit
===> Choose: """).strip()

        if choice.isdigit():
            choice = int(choice)
            break
        else:
            print("You must enter a number.")

    if choice == 1:
        add_student()
    elif choice == 2:
        add_grade()
    elif choice == 3:
        name = input("Enter student name: ").strip()
        if name in grades:
            print(f"{name}'s average: {get_average(name)}")
        else:
            print("Student not found.")
    elif choice == 4:
        display_all()
    elif choice == 5:
        print("Goodbye!")
        # Optional: print the full dictionary so you can see the data
        # print(grades)   # This line was originally here, I've commented it out.
        break
    else:
        print("Invalid choice. Please try again.")
