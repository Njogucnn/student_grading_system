
total_students = int(input("How many students do you want to enter: "))

results = {}

for i in range(total_students):
    student_name = input("Enter the name of the student: ").title()  # capitalize name
    subjects = ["Maths", "English", "Science"]
    marks = []
    for sub in subjects:
        mark = int(input(f"Enter marks for {sub}: "))
        marks.append(mark)
    results[student_name] = marks

def calculate_grade(marks_list):
    average = sum(marks_list) / len(marks_list)
    if average >= 80:
        grade = 'A'
    elif average >= 60:
        grade = 'B'
    elif average >= 40:
        grade = 'C'
    else:
        grade = 'F'
    return average, grade

print("\n--- STUDENT RESULTS ---")
for name, marks in results.items():
    avg, grade = calculate_grade(marks)
    print(f"{name}: Marks = {marks}, Average = {avg:.2f}, Grade = {grade}")
