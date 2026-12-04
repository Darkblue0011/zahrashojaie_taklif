# -*- coding: utf-8 -*-
"""
تمرین17: تبدیل حلقه for به whi
"""


def count_while(start, end):

    number = []

    i = start

    while i <= end:
        number.append(i)
        i = i + 1

    return number


result = count_while(1, 20)

print(result)
