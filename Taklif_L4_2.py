# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 12:43:55 2026

@author: LENOVO
"""

"""
TAKLIF 2
هشدار باتری

"""

battery=float(input('enter percentage battery:'))
if battery>0 and battery<20 and battery<=100:
    print('connect the charger')
elif battery==0:
    print('turned off')
elif battery==20:
    print('turn on battery saver')  
elif 20<battery<=100:
    print(' battery OK')
else:
    print('donot ha)ve battery  negative charge or more than 100')
    
    
print('it was checked')


"""
battery=float(input('enter percentage battery:'))
battery=[battery>0,battery<20,battery<=100]
if all( battery):
    print('connect the charger')
elif battery==0:
    print('turned off')
elif battery==20:
    print('turn on battery saver')  
elif 20<battery<=100:
    print(' battery OK')
else:
    print('donot ha)ve battery  negative charge or more than 100')
    
print('it was checked')

"""