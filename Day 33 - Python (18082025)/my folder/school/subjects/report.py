import csv

def generate_subject_report(students_file="students.csv", teachers_file="teachers.json"):
    try:
        with open(students_file, "r") as f:
            students = list(csv.DictReader(f))

        import json
        with open(teachers_file, "r") as f:
            teachers = json.load(f)

        print("\n📊 Subject Report")
        for t in teachers:
            print(f"Subject: {t['subject']} | Teacher: {t['name']}")
            print("Students:")
            for s in students:
                print(f" - {s['name']}")
            print("-" * 30)

    except Exception as e:
        print(f"⚠️ Error generating report: {e}")
