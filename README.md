# zahrashojaie_taklif
[Taklif_L4_1.py](https://github.com/user-attachments/files/35486632/Taklif_L4_1.py)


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
