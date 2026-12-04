# -*- coding: utf-8 -*-
"""
تمرین 7:ایجاد لیست جدید
"""
"""
num= [2, 3, 4, 5, 6,7,8]

squares = []

for i in num:
    squares.append(i ** 2)

print('اعداد اصلی:', num)
print(' توان دوم:', squares)
"""

def power_num(num):

    squares = []

    for i in num:
        squares.append(i ** 2)

    return squares


num = [2, 3, 4, 5, 6,7,8]

result = power_num(num)

print('لیست جدید:', result)