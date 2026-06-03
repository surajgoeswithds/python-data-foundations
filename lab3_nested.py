university_data = {
    "campus_name": "Odisha Central University",
    "departments": [
        {
            "dept_name": "Data Science",
            "students": [
                {"name": "Suraj", "gpa": 9.2},
                {"name": "Rahul", "gpa": 7.8}
            ]
        },
        {
            "dept_name": "Web Dev",
            "students": [
                {"name": "Amit", "gpa": 8.5},
                {"name": "Priya", "gpa": 6.4}
            ]
        }
    ]
}

# You must write a nested loop system that digs through this hierarchy and prints only the names of students who have a GPA greater than 8.0.
for a in university_data["departments"]:
    for student in a["students"]:
        if student["gpa"] > 8:
            print(student["namegit init"])
    
