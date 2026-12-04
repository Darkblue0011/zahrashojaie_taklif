# -*- coding: utf-8 -*-
"""
تمرین20: دریافت عدد معتر
"""

def get_number():

    while True:

        num = int(input('یک عدد از 1 تا 100 وارد کنید: '))

        if 1 <= num <= 100:
            return num

        else:
            print('عدد نامعتبر است! try again.')


result = get_number()

print('عدد معتبر:', result)