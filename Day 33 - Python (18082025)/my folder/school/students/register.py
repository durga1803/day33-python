import csv
import json
import pickle

students = []

def add_student(student_id, name, age):
    student = {"id": student_id, "name": name, "age": age}
    students.append(student)
    print(f"✅ Student registered: {student}")

def save_students_csv(filename="students.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "age"])
        writer.writeheader()
        writer.writerows(students)

def save_students_json(filename="students.json"):
    with open(filename, "w") as f:
        json.dump(students, f, indent=4)

def save_students_pickle(filename="students.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(students, f)
