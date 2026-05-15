# Dictionary with student details
student_registry = {
   "CS101": ("Ram", "Computer Science", 2029),
   "CS102": ("Raj", "Computer Science", 2029),
   "EE103": ("Sita", "Electrical Engineering", 2029),
   "EE104": ("Rahul", "Electrical Engineering", 2029)
}

# Adding new student
student_registry["EE105"] = ("Riya", "Electrical Engineering", 2029)

# Dictionary for courses and grades
student_courses = {
    "CS101": [("Python", 90), ("DBMS", 98), ("Maths", 97)],
    "CS102": [("Python", 91), ("DBMS", 87), ("Maths", 90)],
    "EE103": [("Electrical Machines", 98), ("Machine Design", 95), ("Maths", 99)],
    "EE104": [("Electrical Machines", 64), ("Machine Design", 50), ("Maths", 51)],
    "EE105": [("Electrical Machines", 90), ("Machine Design", 86), ("Maths", 87)]
}

# Display student details with total marks and CGPA
for sid, details in student_registry.items():
    name, major, year = details

    print("\nStudent ID:", sid)
    print("Name:", name)
    print("Major:", major)
    print("Graduation Year:", year)

    print("Courses and Grades:")

    total = 0
    count = 0

    for course, grade in student_courses[sid]:
        print(course, ":", grade)
        total += grade
        count += 1

    # Calculate CGPA
    average = total / count
    cgpa = average / 10

    print("Total Marks:", total)
    print("CGPA:", round(cgpa, 2))
