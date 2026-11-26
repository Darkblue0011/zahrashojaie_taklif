# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 22:34:52 2026

@author: LENOVO
"""
"""
TAKLIF_7
ماشین حساب
"""


num1 = float(input('enter number 1: '))
num2 = float(input('enter number 2: '))

operator = input('enter operation (+, -, *, /):')

if operator == '+':
    output = num1 - num2
    print('Reverse operation: subtraction')
    print('result:',output)

elif operator == '-':
    output = num1 + num2
    print('Reverse operation: plural')
    print('result:',output)

elif operator == '*':
    if num2 == 0:
        print('division by zero is not possible')
    else:
        output = num1 / num2
        print('Reverse operation: division')
        print('result:',output)
        
elif operator == '/':
    output = num1 * num2
    print('Reverse operation: multiplication')
    print('result:',output)
            
else:
    print('there is no operator')
    
