import csv
import os

FILE_NAME = "students.csv"


def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, name, age, course, marks])

    print("✅ Student added successfully!")


def view_students():
    if os.stat(FILE_NAME).st_size == 0:
        print("❌ No records found")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def update_student():
    sid = input("Enter Student ID to update: ")
    updated_rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        found = False

        for row in reader:
            if row and row[0] == sid:
                found = True
                name = input("Enter new Name: ")
                age = input("Enter new Age: ")
                course = input("Enter new Course: ")
                marks = input("Enter new Marks: ")
                updated_rows.append([sid, name, age, course, marks])
            else:
                updated_rows.append(row)

    if found:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(updated_rows)
        print("✅ Student updated successfully!")
    else:
        print("❌ Student ID not found")


def delete_student():
    sid = input("Enter Student ID to delete: ")
    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        found = False

        for row in reader:
            if row and row[0] == sid:
                found = True
            else:
                rows.append(row)

    if found:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print("✅ Student deleted successfully!")
    else:
        print("❌ Student ID not found")


def menu():
    while True:
        print("\n--- Student Record Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("👋 Exiting program")
            break
        else:
            print("❌ Invalid choice")

menu()