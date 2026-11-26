# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 22:22:29 2026

@author: LENOVO
"""

"""
TAKLIF_6
 ورود به کلاس
"""

users = ['zahra','reza','mina','ali','roya','taha','sara','mohsen','yara']

username = input('enter username: ')

if username in users:
    pas = input('enter password: ')

    if pas == "python123":
        print('welcome',username)
    else:
        print('password is wrong')

else:
    print('user not found')
    
    
    
