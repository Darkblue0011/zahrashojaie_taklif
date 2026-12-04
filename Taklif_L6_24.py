
"""
TAKLIF_24
"""


def guess_number_conditional(secret_number):
    guess = 0
    count = 0

    while guess != secret_number:
        guess = int(input('Guess the number: '))
        count += 1

        if guess < secret_number:
            print('Too Low')
        elif guess > secret_number:
            print('Too High')
        else:
            print('Correct!')

    return count



#روش دوم


def guess_number_break(secret_number):
    count = 0

    while True:
        guess = int(input('Guess the number: '))
        count += 1

        if guess < secret_number:
            print('Too Low')
        elif guess > secret_number:
            print('Too High')
        else:
            print('Correct!')
            break

    return count