# -*- coding: utf-8 -*-
"""
تمرین13:فیلرت دانشجویان بر اساس نمره
"""

def filter_grade(student, min_grade):

    result = []

    for name, grade in student:

        if grade >= min_grade:
            result.append(name)

    return result


student = [
    ('reza', 15),
    ('amin', 18),
    ('tara', 11),
    ('sahar', 14),
    ('ali', 19),('darya',17)]


output = filter_grade(student, 15)

print(output)