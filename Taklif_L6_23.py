
"""
محدودیت پسورد
"""

def login_with_limit(correct_password, max_attempts):
    attempts = 0

    while True:
        password = input('Enter password: ')
        attempts += 1

        if password == correct_password:
            print('Login Successful')
            return True

        else:
            remaining = max_attempts - attempts
            print('Wrong Password')

            if remaining > 0:
                print('Remaining attempts:', remaining)
            else:
                print('Account Locked')
                return False
