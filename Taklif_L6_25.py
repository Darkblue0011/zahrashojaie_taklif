
"""
TAKLIF_25
"""


def user_management_menu(users):
    while True:
        print('\n1. Exit')
        print('2. User Search')
        print('3. Users Show')
        print('4. User Add')

        choice = input('Enter your choice: ')

        if choice == '1':
            return users

        elif choice == '2':
            name = input('Enter username to search: ')
            if name in users:
                print('User Found')
            else:
                print('User Not Found')

        elif choice == '3':
            print(users)

        elif choice == '4':
            name = input('Enter new username: ')
            users.append(name)
            print('User Added')

        else:
            print('Choice Invalid')