# -*- coding: utf-8 -*-
"""
تمرین9: پیدا کردن عدد مورد نظر
"""


"""
num = [10, 20, 30, 40, 50,60,70,80]

search = int(input('enter in number: '))

found = False

for i in num:
    if i == search:
        found = True
        break

if found:
    print("Found Number")
else:
    print("Number Not Found")
"""


def search_num(number, search):

    for i in number:
        if i == search:
            print('Found Number')
            return

    print('Number Not Found')


number = [10, 20, 30, 40, 50,60,70,80]

search = int(input('enter in number: '))

search_num(number, search)