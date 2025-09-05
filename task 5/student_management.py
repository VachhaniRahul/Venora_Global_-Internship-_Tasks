import csv
import os

FILE_NAME = "students.csv"


def init_file():
    """Create CSV file with headers if not exists."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Course"])


def add_student():
    """Add new student to the system with duplicate ID check."""
    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()

    # First check if ID exists
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] == student_id:
                print("❌ Student ID already exists. Try again.")
                return

    # If not exists, append new student
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, course])

    print("✅ Student added successfully!")


def view_students():
    """View all students."""
    if not os.path.exists(FILE_NAME):
        print("⚠ No students found.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        students = list(reader)



    if len(students) <= 1:
        print("⚠ No student records yet.")
        return

    print("\n=== All Students ===")
    for row in students:
        print(" | ".join(row))


def search_student():
    """Search student by ID."""
    student_id = input("Enter Student ID to search: ").strip()
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] == student_id:
                print(f"✅ Found: ID={row['ID']}, Name={row['Name']}, Age={row['Age']}, Course={row['Course']}")
                found = True
                break

    if not found:
        print("❌ Student not found.")


def update_student():
    """Update student details by ID."""
    student_id = input("Enter Student ID to update: ").strip()
    updated = False

    rows = []
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] == student_id:
                print(f"Editing {row['Name']}'s record...")
                row["Name"] = input(f"Enter new name (current: {row['Name']}): ") or row["Name"]
                row["Age"] = input(f"Enter new age (current: {row['Age']}): ") or row["Age"]
                row["Course"] = input(f"Enter new course (current: {row['Course']}): ") or row["Course"]
                updated = True
            rows.append(row)

    if updated:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Age", "Course"])
            writer.writeheader()
            writer.writerows(rows)
        print("✅ Student updated successfully!")
    else:
        print("❌ Student not found.")


def delete_student():
    """Delete student by ID."""
    student_id = input("Enter Student ID to delete: ").strip()
    deleted = False

    rows = []
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["ID"] != student_id:
                rows.append(row)
            else:
                deleted = True

    if deleted:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Age", "Course"])
            writer.writeheader()
            writer.writerows(rows)
        print("✅ Student deleted successfully!")
    else:
        print("❌ Student not found.")


def main():
    init_file()
    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
