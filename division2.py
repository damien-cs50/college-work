# class on 1/28

def main():
    num1 = int(input('Enter number 1: '))
    num2 = int(input('Enter number 2: '))

    if num2 != 0:
        result = num1 / num2

        print(num1, 'divided by', num2, 'is', result)

    else:
        print('Cannot divide by 0')

main()
