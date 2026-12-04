# -*- coding: utf-8 -*-
"""
تمرین16: سیستم مدیریت نمرات دانشجویان
"""

def analyze_student(student):

    all_student = []
    failed_student = []
    above_avg = []

    total = 0

    for name, age, grade in student:

        all_student.append((name, age, grade))

        total = total + grade

        if grade < 10:
            failed_student.append(name)

    avg = total / len(student)

    top_name = student[0][0]
    top_grade = student[0][2]

    for name, age, grade in student:

        if grade > top_grade:
            top_grade = grade
            top_name = name

    
    for name, age, grade in student:

        if grade > avg:
            above_avg.append(name)

    return all_student, failed_student, avg, top_name, above_avg

student = [
    ('nima', 19, 12),
    ('reza', 21, 20),
    ('sara', 23, 9),
    ('mona', 20, 15),
    ('amin', 22, 18),
    ('ali', 24, 7)]


result = analyze_student(student)

print('infostudent:', result[0])
print('rejectstudent:', result[1])
print('averageclass:', result[2])
print('topstudent:', result[3])
print('above-average student:', result[4])