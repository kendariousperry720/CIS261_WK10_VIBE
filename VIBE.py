# Kendarious Perry
# CIS261
# WK10 VIBE Coding - Student Grade Calculator

import os
import sys

DATA_FILE = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Calculate the average of three test scores rounded to 2 decimal places."""
    return round((test1 + test2 + test3) / 3.0, 2)


def calculate_grade(average):
    """Determine letter grade based on average score."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_valid_score(prompt):
    """Prompt user for a valid numeric test score between 0 and 100."""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a numeric score.")


def load_students():
    """Load existing student records from the pipe-delimited text file."""
    students = []
    if not os.path.exists(DATA_FILE):
        return students

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 7:
                    students.append({
                        "name": parts[0],
                        "id": parts[1],
                        "test1": float(parts[2]),
                        "test2": float(parts[3]),
                        "test3": float(parts[4]),
                        "average": float(parts[5]),
                        "grade": parts[6],
                    })
        print(f"✓ Loaded {len(students)} student record(s) from {DATA_FILE}.")
    except (OSError, ValueError) as e:
        print(f"Error loading student records: {e}")

    return students


def save_students(students):
    """Save all student records to the pipe-delimited text file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for s in students:
                line = (
                    f"{s['name']}|{s['id']}|"
                    f"{s['test1']:.2f}|{s['test2']:.2f}|{s['test3']:.2f}|"
                    f"{s['average']:.2f}|{s['grade']}\n"
                )
                file.write(line)
        print(f"✓ Saved {len(students)} student record(s) to file.")
    except OSError as e:
        print(f"Error saving student records: {e}")


def add_student(students):
    """Prompt for student details, compute average/grade, and append record."""
    print("\n" + "=" * 50)
    print("ADD NEW STUDENT")
    print("=" * 50)
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    test1 = get_valid_score("Enter Test 1 score: ")
    test2 = get_valid_score("Enter Test 2 score: ")
    test3 = get_valid_score("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"✓ Added student: {name} (ID: {student_id})")
    print(f"Average: {average:.2f} | Grade: {grade}")


def display_all_students(students):
    """Display all student records in a formatted table."""
    print("\n" + "=" * 75)
    print("ALL STUDENT RECORDS")
    print("=" * 75)
    if not students:
        print("No student records found.")
        return

    print(
        f"{'Name':<20} {'ID':<10} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print("-" * 75)
    for s in students:
        print(
            f"{s['name']:<20} {s['id']:<10} {s['test1']:>8.2f} {s['test2']:>8.2f} "
            f"{s['test3']:>8.2f} {s['average']:>9.2f} {s['grade']:>7}"
        )
    print("-" * 75)
    print(f"Total students: {len(students)}")


def search_student(students):
    """Search for a student by name (case-insensitive)."""
    print("\n" + "=" * 50)
    print("SEARCH STUDENT")
    print("=" * 50)
    query = input("Enter student name to search: ").strip()
    matches = [s for s in students if s["name"].lower() == query.lower()]

    if not matches:
        print(f"No student found with name: {query}")
        return

    for s in matches:
        print("\nFound student:")
        print(f"Name: {s['name']}")
        print(f"ID: {s['id']}")
        print(f"Test 1: {s['test1']:.2f}")
        print(f"Test 2: {s['test2']:.2f}")
        print(f"Test 3: {s['test3']:.2f}")
        print(f"Average: {s['average']:.2f}")
        print(f"Grade: {s['grade']}")


def view_class_statistics(students):
    """Calculate and display class-wide statistics and grade distribution."""
    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)
    if not students:
        print("No student records available to calculate statistics.")
        return

    averages = [s["average"] for s in students]
    class_avg = sum(averages) / len(averages)
    highest = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest Average: {lowest['average']:.2f} ({lowest['name']})")

    grade_counts = {}
    for s in students:
        grade_counts[s["grade"]] = grade_counts.get(s["grade"], 0) + 1

    print("Grade Distribution:")
    for grade in ["A", "B", "C", "D", "F"]:
        if grade in grade_counts:
            print(f"  {grade}: {grade_counts[grade]} student(s)")


def get_menu_choice():
    """Read menu selection or detect ESC key press to exit."""
    prompt = "Select an option (1-5) or press ESC to exit: "
    if os.name == "nt":
        import msvcrt

        sys.stdout.write(prompt)
        sys.stdout.flush()
        chars = []
        while True:
            ch = msvcrt.getwch()
            if ch == "\x1b":  # ESC key
                print("ESC")
                return "ESC"
            elif ch in ("\r", "\n"):
                print()
                return "".join(chars).strip()
            elif ch == "\b":
                if chars:
                    chars.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
            else:
                chars.append(ch)
                sys.stdout.write(ch)
                sys.stdout.flush()
    else:
        choice = input(prompt).strip()
        if choice == "\x1b":
            return "ESC"
        return choice


def main():
    """Main program loop for the Student Grade Calculator."""
    print("=" * 50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("=" * 50)
    students = load_students()

    while True:
        print("\n" + "=" * 50)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 50)
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or press ESC)")
        print("=" * 50)

        choice = get_menu_choice()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            view_class_statistics(students)
        elif choice in ("5", "ESC"):
            print("Saving records...")
            save_students(students)
            print("Thank you for using Student Grade Calculator!")
            break
        else:
            print("Invalid selection. Please enter 1-5 or press ESC.")


if __name__ == "__main__":
    main()