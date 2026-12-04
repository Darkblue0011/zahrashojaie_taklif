# -*- coding: utf-8 -*-
"""
تمرین5 : بررسی اعداد زوج در لیست
"""
"""
num = [5, 15, 8, 17, 20, 3, 40, 9, 6, 11,18,24]

even_num = []
count = 0

for i in num:
    if i % 2 == 0:
        even_num.append(i)
        count = count + 1

print('اعداد زوج:', even_num)
print('تعداد اعداد زوج:', count)
"""

def find_even(num):

    even_num = []
    count = 0

    for i in num:
        if i % 2 == 0:
            even_num.append(i)
            count += 1

    print('اعداد زوج:', even_num)
    print('تعداد اعداد زوج:', count)


numbers = [12, 5, 8, 17, 20, 3, 14, 9, 6, 11]

find_even(num)