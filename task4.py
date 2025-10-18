processed_results = [
{'student_name': 'Анна', 'score': 91, 'passed': True},
{'student_name': 'Богдан', 'score': 58, 'passed': False},
{'student_name': 'Вікторія', 'score': 75, 'passed': True},
{'student_name': 'Григорій', 'score': 45, 'passed': False}
]
successful_students = [] # 1
for student in processed_results:
    if student["passed"]: successful_students.append(student) # 2
total = len(successful_students)
S = 0
for student in successful_students: S += student["score"]
print(f"Всього студентів склало іспит: {total}"
      f"\nСередній бал успішних студентів: {S/total}")