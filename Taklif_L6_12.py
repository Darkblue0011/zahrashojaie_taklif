
"""
تمرین12: اطالعات دانشجویان

تکالیف درس 6
"""

def data_student(student):

    result = []

    for name, age in student:
        txt = f'Age : {age} , Name : {name}'
        result.append(txt)

    return result


student= [
    ("Mina", 23),
    ("Nima", 20),
    ("Reza", 25),
    ("Sara", 19),
    ("Ali", 22)]


output = data_student(student)

print(output)