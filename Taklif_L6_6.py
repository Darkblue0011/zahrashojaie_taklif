# -*- coding: utf-8 -*-
"""
تمرین 6: مجموع و میانگین نمرات
"""
"""
scores = [16,18, 14, 20, 17,15,19]

total = 0

for i in scores:
    total = total + i

avg = total / len(scores)

print('مجموع نمرات:', total)
print('میانگین نمرات:', avg)
"""

def calculate_scores(scores):

    total = 0

    for i in scores:
        total = total + i

    avg = total / len(scores)

    print('مجموع نمرات:', total)
    print('میانگین نمرات:', avg)


scores = [16,18, 14, 20, 17,15,16]

calculate_scores(scores)