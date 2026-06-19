
all_students = {
    "Ada", "Godswill", "Chinedu", "David", "Esther",
    "Faith", "Grace", "Henry", "Ifeanyi", "Janet"
}

monday = {
    "Ada", "Bola", "Chinedu", "Faith", "Henry", "Janet"
}

tuesday = {
    "Ada", "David", "Esther", "Faith", "Henry", "Ifeanyi"
}

wednesday = {
    "Ada", "Bola", "Faith", "Grace", "Henry", "Ifeanyi"
}

all_three_days = monday & tuesday & wednesday

perfect_attendance = all_three_days

missed_at_least_one = all_students - perfect_attendance

came_only_once = set()

for student in all_students:

    attendance_count = 0

    if student in monday:
        attendance_count += 1

    if student in tuesday:
        attendance_count += 1

    if student in wednesday:
        attendance_count += 1

    if attendance_count == 1:
       came_only_once.add(student)
attended_at_least_once = monday | tuesday | wednesday

never_attended = all_students - attended_at_least_once

print("CLASS ATTENDANCE TRACKER")
print("-" * 30)

print("\nStudents who attended all 3 days:")
print(all_three_days)

print("\nStudents who missed at least one day:")
print(missed_at_least_one)

print("\nStudents who attended only one day:")
print(came_only_once)

print("\nStudents who never attended:")
print(never_attended)