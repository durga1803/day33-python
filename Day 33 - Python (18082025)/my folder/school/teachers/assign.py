import json

assignments = []

def assign_teacher(teacher_id, name, subject):
    teacher = {"id": teacher_id, "name": name, "subject": subject}
    assignments.append(teacher)
    print(f"👩‍🏫 Teacher assigned: {teacher}")

def save_assignments_json(filename="teachers.json"):
    with open(filename, "w") as f:
        json.dump(assignments, f, indent=4)
