# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 15:29:07 2026

@author: LENOVO
"""

"""
TAKLIF_5
 بررسی رمز عبور
"""
"""
pas=input('ramz khod ra vard konid: ').upper()
if len(pas) < 8 and pas.isdigit() and " " in pas:
    print(' error pasword')

if len(pas) < 8:
    print('password is short')

if pas.isdigit():
    print('password is just numbers')

if " " in pas:
    print('password is missing')   
"""

    


"""
pas=input('ramz khod ra vard konid: ')

if len(pas) < 8:
    print('password is short')

    if pas.isdigit():
        print('password is just numbers')

    if " " in pas:
        print('password is missing')

else:
    if not( pas.isdigit()):
       
        if len(pas)> 8:
         
            if not (" " in pas):
                print('password is ok')
       
        
"""       
        
   



    
    
 
    
 
pas = input('ramz khod ra vard konid: ')

if all([len(pas) < 8, pas.isdigit()]):
    print('password is short')
    print('password is just numbers')

elif all([len(pas) < 8, " " in pas]):
    print('password is short')
    print('password is missing')

elif all([pas.isdigit(), " " in pas]):
    print('password is just numbers')
    print('password is missing')

elif all([len(pas) < 8, pas.isdigit(), " " in pas]):
    print('password is short')
    print('password is just numbers')
    print('password is missing')

else:
    if len(pas) < 8:
        print('password is short')
    if pas.isdigit():
        print('password is just numbers')
    if " " in pas:
        print('password is missing')

    if len(pas) >= 8 and not pas.isdigit() and " " not in pas:
        print('password is ok')



