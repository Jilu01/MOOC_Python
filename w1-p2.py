# Create Lists
sname = []
marks = []

# Enter & Store Students Name and Marks
for i in range(10):
    print(f"\nEnter Student Details {i + 1}")

    name = input("Enter Student Name : ")
    mark = int(input("Enter Student Marks : "))

    sname.append(name)
    marks.append(mark)

# Display Marks List
print(f"\nMarks List : {marks}")

# Convert List into Tuple
mark_tuple = tuple(marks)

print(f"Marks In Tuple Store Data : {mark_tuple}")

# Store Student Data In Dictionary
students = {}

for i in range(len(sname)):
    students[sname[i]] = marks[i]

print(f"\nStudent Dictionary : {students}")

# Find Highest, Lowest and Average Marks
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

print(f"\nHighest Marks : {highest}")
print(f"Lowest Marks : {lowest}")
print(f"Average Marks : {average}")

# Display Students Scoring Above Average
print("\nStudents Score Above Average:")

for name, mark in students.items():
    if mark > average:
        print(f"{name} : {mark}")

# Remove Duplicate Marks using Set
unique_marks = set(marks)

print(f"\nUnique Marks : {unique_marks}")
