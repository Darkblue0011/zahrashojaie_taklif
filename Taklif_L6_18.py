# -*- coding: utf-8 -*-
"""
مرین18: پیادهسازی range با whil
"""

def select_range(start, stop, step):

    number = []

    i = start

    while i < stop:
        number.append(i)
        i = i + step

    return number


result = select_range(3, 15, 2)

print(result)