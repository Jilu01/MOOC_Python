# Lists
roll_numbers = []
student_names = []
student_marks = []

# Subjects
subjects = [
    "Python",
    "Java",
    "C++",
    "Cloud",
    "Cyber Security"
]

# Total Number of students
n = 10


# ==========================================
# 10 Students Details
# ==========================================

print("==========================================")
print("   ENTER DETAILS OF 10 STUDENTS")
print("==========================================")

for i in range(n):

    print(f"\n---------- Student {i + 1} ----------")

    roll = int(input("Enter Roll Number : "))
    name = input("Enter Student Name : ")

    marks = []

    for subject in subjects:
        mark = int(input(f"Enter {subject} Marks : "))
        marks.append(mark)

    roll_numbers.append(roll)
    student_names.append(name)
    student_marks.append(marks)


# ==========================================
# Store Data Using Dictionary
# ==========================================

students = {}

for i in range(n):

    total = sum(student_marks[i])

    percentage = total / 5

    # Grade
    if percentage >= 90:
        grade = "A"

    elif percentage >= 75:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 40:
        grade = "D"

    else:
        grade = "F"

    students[roll_numbers[i]] = {
        "name": student_names[i],
        "marks": tuple(student_marks[i]),
        "total": total,
        "percentage": percentage,
        "grade": grade
    }


# ==========================================
# Display Each Student Result
# ==========================================

print("\n\n==========================================")
print("          STUDENT RESULTS")
print("==========================================")

for roll, data in students.items():

    print("\n------------------------------------------")
    print("Roll Number :", roll)
    print("Name        :", data["name"])
    print("Marks       :", data["marks"])
    print("Total Marks :", data["total"])
    print("Percentage  :", round(data["percentage"], 2), "%")
    print("Grade       :", data["grade"])


# ==========================================
# Class Average Percentage
# ==========================================

total_percentage = 0

for data in students.values():
    total_percentage += data["percentage"]

class_average = total_percentage / len(students)

print("\n==========================================")
print("Class Average Percentage :",
      round(class_average, 2), "%")


# ==========================================
# Highest Scorer
# ==========================================

highest_marks = max(
    data["total"]
    for data in students.values()
)

print("\n==========================================")
print("Highest Scorer")
print("==========================================")

for data in students.values():

    if data["total"] == highest_marks:
        print(data["name"], "-", data["total"])


# ==========================================
# Lowest Scorer
# ==========================================

lowest_marks = min(
    data["total"]
    for data in students.values()
)

print("\n==========================================")
print("Lowest Scorer")
print("==========================================")

for data in students.values():

    if data["total"] == lowest_marks:
        print(data["name"], "-", data["total"])


# ==========================================
# Students Above Class Average
# ==========================================

print("\n==========================================")
print("Students Above Class Average")
print("==========================================")

for data in students.values():

    if data["percentage"] > class_average:
        print(
            data["name"],
            "-",
            round(data["percentage"], 2), "%"
        )


# ==========================================
# Students Failed In One Or More Subjects
# ==========================================

print("\n==========================================")
print("Students Failed In One Or More Subjects")
print("==========================================")

failed_students = []

for data in students.values():

    for mark in data["marks"]:

        if mark < 40:

            failed_students.append(data["name"])
            break


if len(failed_students) == 0:
    print("No Failed Students")

else:

    for name in failed_students:
        print(name)


# ==========================================
# Grade-Wise Dictionary
# Key   = Grade
# Value = List of Students
# ==========================================

grade_dict = {}

for data in students.values():

    grade = data["grade"]
    name = data["name"]

    if grade not in grade_dict:
        grade_dict[grade] = []

    grade_dict[grade].append(name)


print("\n==========================================")
print("Grade-Wise Student Dictionary")
print("==========================================")

for grade, names in grade_dict.items():

    print(grade, ":", names)


# ==========================================
# Alphabetical Order
# Original Records Not Modified
# ==========================================

sorted_names = sorted(student_names)

print("\n==========================================")
print("Students In Alphabetical Order")
print("==========================================")

for name in sorted_names:
    print(name)


# ==========================================
# Second-Highest Scorer
# Without Sorting Entire Dataset
# ==========================================

highest = -1
second_highest = -1

for data in students.values():

    total = data["total"]

    if total > highest:

        second_highest = highest
        highest = total

    elif total > second_highest and total != highest:

        second_highest = total


print("\n==========================================")
print("Second-Highest Scorer(s)")
print("==========================================")

if second_highest == -1:

    print("Second-highest scorer does not exist.")

else:

    for data in students.values():

        if data["total"] == second_highest:

            print(
                data["name"],
                "-",
                data["total"]
            )


# ==========================================
# Subject With Highest Class Average
# ==========================================

subject_averages = []

for i in range(5):

    total = 0

    for marks in student_marks:
        total += marks[i]

    average = total / n

    subject_averages.append(average)


highest_average = max(subject_averages)

index = subject_averages.index(highest_average)


print("\n==========================================")
print("Subject With Highest Average Marks")
print("==========================================")

print(
    "Subject :",
    subjects[index]
)

print(
    "Average :",
    round(highest_average, 2)
)


# ==========================================
# Remove Duplicate Names
#     And Report Duplicate Entries
# ==========================================

unique_names = set()
duplicate_names = set()

for name in student_names:

    if name in unique_names:

        duplicate_names.add(name)

    else:

        unique_names.add(name)


print("\n==========================================")
print("Duplicate Student Names")
print("==========================================")

if len(duplicate_names) == 0:

    print("No Duplicate Names")

else:

    for name in duplicate_names:

        print(
            name,
            "- Appears",
            student_names.count(name),
            "times"
        )

