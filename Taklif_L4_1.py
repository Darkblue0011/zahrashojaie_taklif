# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 12:18:27 2026

@author: LENOVO
"""

"""
TAKLIF_AVAL
مثبت یا منفی
زوج یا فرد

"""
num=float(input('enter num: '))
if num>0:
    print('positive')
    if num%2==0:
        print('couple')
    else:
        print('the person')
       
elif num<0:
    print('negative')
    if num%2==0:
        print('couple')
    else:
        print('the person')
else:
    print('num=0 not true')