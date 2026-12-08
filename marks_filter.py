students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Amit", "marks": 45},
    {"name": "Rohit", "marks": 92},
    {"name": "Neha", "marks": 35},
    {"name": "Priya", "marks": 76}
]

# Passed students
passed = [
    student["name"]
    for student in students
    if student["marks"] >= 40
]

# Failed students
failed = [
    student["name"]
    for student in students
    if student["marks"] < 40
]

# Topper
toppers = [
    student["name"]
    for student in students
    if student["marks"] >= 80
]

print("Passed Students:", passed)
print("Failed Students:", failed)
print("Topper Students:", toppers)