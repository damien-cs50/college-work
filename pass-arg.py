# this program demos an argument being passed to a function

def main():
    value = 5
    show_double(value)
    print('End.')

def show_double(number):
    result = number * 2
    print('The result is', result)

main()
