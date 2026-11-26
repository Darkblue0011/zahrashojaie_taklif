# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 15:12:32 2026

@author: LENOVO
"""

"""
TAKLIF_4
هزینه ارسال

"""
kharid=abs(int(input('mablagh kharid: ')))
if kharid>1000000:
    print(' hazine ersal rayegan')
    
elif 500000<=kharid<1000000:
    print('hazine ersal 30000 toman')
elif kharid<500000:
    print('hazine ersal 60000 toman')
    
print('ba tashakor az kharid shoma')
    