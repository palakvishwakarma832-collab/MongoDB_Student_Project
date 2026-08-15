from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["Student_Project"]

collection = db["students"]

print("MongoDB Connected Successfully!")

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        course = input("Enter student course: ")

        student = {
            "name": name,
            "age": age,
            "course": course
        }

        collection.insert_one(student)

        print("Student added successfully!")

    elif choice == "2":

        print("\n===== All Students =====")

        for student in collection.find():
            print(student)

    elif choice == "3":

        name = input("Enter student name to search: ")

        student = collection.find_one({"name": name})

        if student:
            print("\nStudent found:")
            print(student)
        else:
            print("Student not found!")

    elif choice == "4":

        name = input("Enter student name to update: ")
        new_age = int(input("Enter new age: "))

        result = collection.update_one(
            {"name": name},
            {"$set": {"age": new_age}}
        )

        if result.matched_count > 0:
            print("Student updated successfully!")
        else:
            print("Student not found!")

    elif choice == "5":

        name = input("Enter student name to delete: ")

        result = collection.delete_one({"name": name})

        if result.deleted_count > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    elif choice == "6":

        print("Thank you for using Student Management System!")
        break

    else:

        print("Invalid choice! Please enter a number from 1 to 6.")