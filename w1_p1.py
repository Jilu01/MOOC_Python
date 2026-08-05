# ==============================
# Student Information Programm
# ==============================

# Input student details
print ("------Enter Students Details-----")
roll_no = int(input("Enter Roll No: "))
name = input("Enter Name: ")
age = int(input("Enter Age: "))

# Input marks of three subjects
print ("------Enter Marks Details-----")
marks1 = int(input("Enter marks of Subject 1: "))
marks2 = int(input("Enter marks of Subject 2: "))
marks3 = int(input("Enter marks of Subject 3: "))

# ==============================
# Calculate total and percentage
# ==============================

total = marks1 + marks2 + marks3
percentage = total / 3

# ==============================
# Check pass or fail
# Minimum 40 marks are required in each subject
 
# ==============================

passed = (marks1 >= 40) and (marks2 >= 40) and (marks3 >= 40)

# ===============
# Display result
# ===============
print("\n+----------------+----------------+")
print ("-----------Persnal Details----------+")
print("| Roll No        |", roll_no)
print("| Name           |", name)
print("| Age            |", age)

print("--------------------------------")
print ("-----------Subject & Marks Details----------+")
print("| Subject 1      |", marks1)
print("| Subject 2      |", marks2)
print("| Subject 3      |", marks3)
print("--------------------------------")
print ("-----------Result Details----------+")
print("| Total Marks    |", total)
print("| Percentage     | {:.2f}%".format(percentage))
print("+----------------+----------------+")


# ==============================
# match lociccal condition
# ==============================
if passed:
    print("Result       : PASS")
else:
    print("Result       : FAIL")
    print("\n")
print (" Minimum 40 marks are required in each subject ")


