from .students import register
from .teachers import assign
from .subjects import report

# Add students
register.add_student(1, "Arun", 15)
register.add_student(2, "Divya", 16)

# Save student data
register.save_students_csv()
register.save_students_json()
register.save_students_pickle()

# Assign teachers
assign.assign_teacher(101, "Mr. Ramesh", "Math")
assign.assign_teacher(102, "Ms. Priya", "Science")
assign.save_assignments_json()

# Generate report
report.generate_subject_report()
