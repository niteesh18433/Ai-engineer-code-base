students = ["Niteesh", "Rahul", "Priya"]

print("Student List:", students)

students.append("Amit")

print("After adding a student:", students)

students[1] = "Arjun"

print("After updating a student:", students)

students.remove("Priya")

print("After removing a student:", students)

print("Total students:", len(students))

print("All students:")

for student in students:
    print(student)