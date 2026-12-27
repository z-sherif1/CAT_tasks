
class Student:
    def __init__(self, student_id, name, level, courses):
        self.student_id = student_id
        self.name = name
        self.level = level
        self.courses = courses


class StudyGroup:
    def __init__(self, group_id, course_code, students):
        self.group_id = group_id
        self.course_code = course_code
        self.students = students


# Read students from file
students = []

with open("students.txt", "r") as f:
    for line in f:
        parts = line.split("|")

        student_id = parts[0].strip()
        name = parts[1].strip()
        level = int(parts[2].replace("level=", "").strip())
        courses = parts[3].replace("courses=", "").strip().split(",")

        student = Student(student_id, name, level, courses)
        students.append(student)


# Get all unique courses
all_courses = set()

for std in students:
    for course in std.courses:
        all_courses.add(course)


# Create study groups
groups = []
group_number = 1

for course in all_courses:

    course_students = []

    for std in students:
        if course in std.courses:
            course_students.append(std)

    print(course, len(course_students))

    student_count = len(course_students)

    if student_count < 3:
        print(f"{course}: No Groups available")

    else:
        group_count = (student_count + 4) // 5

        base_size = student_count // group_count
        remainder = student_count % group_count

        start = 0

        for i in range(group_count):

            group_size = base_size

            if i < remainder:
                group_size += 1

            end = start + group_size

            group_students = course_students[start:end]

            group = StudyGroup(
                f"G{group_number}",
                course,
                group_students
            )

            groups.append(group)

            group_number += 1
            start = end


# Display groups
for group in groups:
    print("Group ID:", group.group_id)
    print("Course:", group.course_code)

    for std in group.students:
        print(std.student_id, std.name)

    print("----------------")
