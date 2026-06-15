# class on 3/4/26
# uses a function to create a list and returns a reference to the list
def main():
    numbers = get_values()

    print('The numbers in the list are:')
    print(numbers)

# the get_values method gets a series of numbers from the user and stores them in a list
# the function returns a reference to the list
def get_values():
    values = []

    again = 'Y'

    while again.upper() == 'Y':
        num = int(input('Enter a number: '))

        values.append(num)

        print('Do you want to enter another?')

        again = input('y = yes, anything else = no: ')

    return values

main()
