# -*- coding: utf-8 -*-
"""
تمرین8:دریافت چند عدد از کاربر
"""
"""
num = []

n = int(input('تعداد اعداد را وارد کنید: '))

for i in range(n):
    num = int(input('یک عدد وارد کنید: '))
    num.append(num)

print('لیست اعداد:', num)

"""

def get_num():

    num = []

    n = int(input('تعداد اعداد را وارد کنید: '))

    for i in range(n):
        num = int(input('عدد را وارد کنید: '))
        num.append(num)

    return num


result = get_num()

print('لیست نهایی:', result)