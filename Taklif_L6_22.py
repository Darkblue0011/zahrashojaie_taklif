
"""
تکلیف22: رمز صحیح
"""

def login_conditional(correct_password):
    password = ""

    while password != correct_password:
        password = input('Enter password: ')

    return True
    
    
    
   #روش دوم
    
    
"""  
    def login_break(correct_password):
    while True:
        password = input('Enter password: ')

        if password == correct_password:
            break

    return True


"""