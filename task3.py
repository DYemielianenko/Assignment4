exam_results = [
{"student_name": "Анна", "score": 91},
{"student_name": "Богдан", "score": 58},
{"student_name": "Вікторія", "score": 75},
{"student_name": "Григорій", "score": 45}
]
passing_score = 60 # Прохідний бал
for student in exam_results: student["passed"] = student["score"]>passing_score
for student in exam_results: print(f"{student["student_name"]}, "
                                   f"{student["score"]}, "
                                   f"passed status: {student["passed"]}")