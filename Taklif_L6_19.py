# -*- coding: utf-8 -*-
"""
تمرین19: محاسبه مجموع با while
"""

def sum_while(n):

    total = 0
    i = 1

    while i <= n:
        total = total + i
        i = i + 1

    return total


result = sum_while(5)

print('sum number:', result)