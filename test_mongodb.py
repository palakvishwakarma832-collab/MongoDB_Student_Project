from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database
db = client["Student_Project"]

# Select collection
collection = db["students"]

print("MongoDB Connected Successfully!")

# Multiple students
students = [
    {
        "name": "Palak",
        "age": 20,
        "course": "BSc IT"
    },
    {
        "name": "Rahul",
        "age": 21,
        "course": "BSc IT"
    },
    {
        "name": "Aisha",
        "age": 20,
        "course": "BCA"
    }
]

# Insert multiple students
collection.insert_many(students)

print("Students added successfully!")

# Display all students
print("\nAll Students:")

for student in collection.find():
    print(student)

# Update Rahul
collection.update_one(
    {"name": "Rahul"},
    {"$set": {"age": 22}}
)

print("Student updated successfully!")

# Display students after update
print("\nStudents after update:")

for student in collection.find():
    print(student)

# Delete Rahul
collection.delete_one({"name": "Rahul"})

print("Student deleted successfully!")

# Display students after deletion
print("\nStudents after deletion:")

for student in collection.find():
    print(student)

    # Find one student
student = collection.find_one({"name": "Aisha"})

print("\nFound Student:")
print(student)

# Add a new student using user input

name = input("Enter student name: ")
age = int(input("Enter student age: "))
course = input("Enter student course: ")

new_student = {
    "name": name,
    "age": age,
    "course": course
}

collection.insert_one(new_student)

print("New student added successfully!")