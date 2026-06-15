# class on 1/28

def main():
    num1 = int(input('Enter a number: '))
    num2 = int(input('Enter another number: '))

    # // operator truncates the result (5 // 2 = 2)
    # / operator gives the decimal answer
    result = num1 / num2

    print(num1, 'divided by', num2, 'is', result)

main()
