def is_prime():
    # get number from user
    chosen_number = int(input('Enter a number to check if it is a prime number: '))

    # loop through every number between 1 and the chosen number
    for count in range(2, chosen_number):
        # write variables to check whole number and non-whole number results
        d1 = chosen_number / count # includes the decimal
        d2 = chosen_number // count # excludes the decimal, always rounds down to the nearest whole number
        v = d1 - d2 # checks if there is a remainder

        # if there is no remainder, the number cannot be prime
        if v == 0:
            print('Your number is not prime')
            return # stops running at the first instance of the chosen number not being prime

    # if the if statement completes without a return, the number is prime
    print('Your number is prime')

is_prime()
