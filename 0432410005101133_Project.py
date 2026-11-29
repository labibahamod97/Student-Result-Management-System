# Name: Labib Ahamod
# Student ID: 0432410005101133
# Project: Student Result Management System

import os

DATA_FILE = "student_records.txt"
students = {}


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(marks)


def calculate_grade(average):
    if average >= 80:
        return "A+"
    elif average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def add_student():
    student_id = input("Enter student ID: ").strip()

    if student_id in students:
        print("This ID already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    marks = []
    for course in range(1, 4):
        while True:
            try:
                mark = float(input("Enter marks for course " + str(course) + " (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    students[student_id] = {"name": name, "marks": marks}
    print("Student added successfully.")


def show_all():
    if not students:
        print("No student records found.")
        return

    print("\nID\tName\t\tMarks\t\tTotal\tAverage\tGrade")
    print("-" * 75)
    for student_id, info in students.items():
        total = calculate_total(info["marks"])
        average = calculate_average(info["marks"])
        grade = calculate_grade(average)
        print(student_id, "\t", info["name"], "\t", info["marks"],
              "\t", total, "\t", round(average, 2), "\t", grade)


def search_student():
    student_id = input("Enter student ID to search: ").strip()

    if student_id not in students:
        print("Student not found.")
        return

    info = students[student_id]
    total = calculate_total(info["marks"])
    average = calculate_average(info["marks"])
    print("ID:", student_id)
    print("Name:", info["name"])
    print("Marks:", info["marks"])
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", calculate_grade(average))


def find_topper():
    if not students:
        print("No student records found.")
        return

    topper_id = ""
    highest_total = -1

    for student_id, info in students.items():
        total = calculate_total(info["marks"])
        if total > highest_total:
            highest_total = total
            topper_id = student_id

    topper = students[topper_id]
    print("Class Topper:", topper["name"])
    print("ID:", topper_id)
    print("Total Marks:", highest_total)
    print("Average:", round(calculate_average(topper["marks"]), 2))


def show_class_average():
    if not students:
        print("No student records found.")
        return

    total_average = 0
    for info in students.values():
        total_average += calculate_average(info["marks"])

    print("Class Average:", round(total_average / len(students), 2))


def show_failed_students():
    found = False
    for student_id, info in students.items():
        if any(mark < 40 for mark in info["marks"]):
            print(student_id, "-", info["name"], "Marks:", info["marks"])
            found = True

    if not found:
        print("No students failed in any course.")


def save_records():
    # Store each record as ID|name|mark1,mark2,mark3
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student_id, info in students.items():
                marks_text = ",".join(str(mark) for mark in info["marks"])
                file.write(student_id + "|" + info["name"] + "|" + marks_text + "\n")
        print("Records saved successfully.")
    except OSError:
        print("Could not save the records.")


def load_records():
    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    student_id, name, marks_text = parts
                    marks = [float(value) for value in marks_text.split(",")]
                    if len(marks) == 3 and all(0 <= mark <= 100 for mark in marks):
                        students[student_id] = {"name": name, "marks": marks}
        print("Records loaded.")
    except (OSError, ValueError):
        print("Could not load the records. Check the data file.")


def main():
    load_records()

    while True:
        print("\n===== STUDENT RESULT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student by ID")
        print("4. Show class topper")
        print("5. Show class average")
        print("6. Show failed students")
        print("7. Save records")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_all()
        elif choice == "3":
            search_student()
        elif choice == "4":
            find_topper()
        elif choice == "5":
            show_class_average()
        elif choice == "6":
            show_failed_students()
        elif choice == "7":
            save_records()
        elif choice == "8":
            save_records()
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()
