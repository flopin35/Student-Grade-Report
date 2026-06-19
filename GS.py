student_name = input("Enter student name: ")
student_class = input("Enter student class: ")
student_age = input("Enter student age: ")
student_dob = input("Enter student Date of Birth: ")
student_attendance = input("Enter student attendance: ")  


maths = int(input("Enter Maths score: "))
english = int(input("Enter English score: "))
science = int(input("Enter Science score: "))
social = int(input("Enter social score: "))
careertech = int(input("Enter Career Technology score:"))
french = int(input("Enter French score: "))
computing = int(input("Enter computing score: "))
rme = int(input("Enter RME score: "))
gh = int(input("Enter Ghanian Language score: "))
ca = int(input("Enter Creative Arts score: "))

def score_to_bece_grade(score):
    if score >= 90:
        return 1
    if score >= 80:
        return 2
    if score >= 70:
        return 3
    if score >= 60:
        return 4
    if score >= 55:
        return 5
    if score >= 50:
        return 6
    if score >= 40:
        return 7
    if score >= 35:
        return 8
    return 9


scores = {
    "Maths": maths,
    "English": english,
    "Science": science,
    "Social": social,
    "Career Technology": careertech,
    "French": french,
    "Computing": computing,
    "RME": rme,
    "Ghanaian Language": gh,
    "Creative Arts": ca,
}

core_subjects = ["English", "Maths", "Science", "Social"]
elective_subjects = ["Career Technology", "French", "Computing", "RME", "Ghanaian Language", "Creative Arts"]

subject_grades = {subject: score_to_bece_grade(score) for subject, score in scores.items()}

core_grade_total = sum(subject_grades[subject] for subject in core_subjects)
best_elective_subjects = sorted(
    elective_subjects,
    key=lambda subject: (subject_grades[subject], subject)
)[:2]
aggregate = core_grade_total + sum(subject_grades[subject] for subject in best_elective_subjects)

total = maths + english + science + social + careertech + french + computing + rme + gh + ca
average = total / 10

if average >= 85:
    grade = "A+"
elif average >= 80:
    grade = "A-"

elif average >= 75:
    grade = "B+"
elif average >= 70:
     grade = "B-"

elif average >= 65:
    grade = "C+"
elif average >= 60:
    grade = "C-"

elif average >= 55:
    grade = "D+"
elif average >= 50:
    grade = "D-"
else:
    grade = "F"

print(student_name, "Report")
print("Student:", student_name)
print("Class:", student_class)
print("Age:", student_age)
print("Date of Birth:", student_dob)
print("Attendance:", student_attendance)
print("Subject Grades (1 = best, 9 = lowest):")
for subject, grade_value in subject_grades.items():
    print(f"  {subject}: {grade_value}")

print("Total:", total)
print("Average:", average)
print("Aggregate:", aggregate, "(lower is better)")
print("Grade:", grade)